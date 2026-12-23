import warnings
import requests
import logging
from typing import Any, Callable, Dict, Optional, TYPE_CHECKING, Union
from .net.environment import PealEnvironment
from .services.utils.base_service import BaseService
from .net.sdk_config import SdkConfig, RetryConfig
import os
from typing import Awaitable

if TYPE_CHECKING:
    from .core.httpx_session import HttpxSessionLike
    from .workspaces.client import WorkspacesClient, AsyncWorkspacesClient
    from .ads.client import AdsClient, AsyncAdsClient
    from .analytics.client import AnalyticsClient, AsyncAnalyticsClient
    from .posts.client import PostsClient, AsyncPostsClient
    from .billing.client import BillingClient, AsyncBillingClient
    from .capabilities.client import CapabilitiesClient, AsyncCapabilitiesClient
    from .queues.client import QueuesClient, AsyncQueuesClient
    from .connect_sessions.client import (
        ConnectSessionsClient,
        AsyncConnectSessionsClient,
    )
    from .connections.client import ConnectionsClient, AsyncConnectionsClient
    from .reviews.client import ReviewsClient, AsyncReviewsClient
    from .media.client import MediaClient, AsyncMediaClient
    from .profiles.client import ProfilesClient, AsyncProfilesClient
    from .webhooks.client import WebhooksClient, AsyncWebhooksClient


class Peal(BaseService):
    """
    Main SDK client for Peal (Fern nested resource layout).
    Exposes each top-level resource as a lazy accessor (`client.<resource>.method(...)`),
    threads a single configured transport down to every nested resource client, and binds
    any ungrouped (root) endpoints directly.
    """

    def __init__(
        self,
        *,
        token: Optional[Union[str, Callable[[], str]]] = None,
        x_post_hog_session_id: Optional[str] = None,
        base_url: Union[PealEnvironment, str, None] = None,
        environment: Optional[PealEnvironment] = None,
        headers: Optional[Dict[str, str]] = None,
        timeout: Optional[float] = None,
        timeout_ms: Optional[int] = None,
        http_client: Optional[requests.Session] = None,
        httpx_client: Optional[Any] = None,
        follow_redirects: bool = True,
        logger: Optional[logging.Logger] = None,
        retry: Optional["RetryConfig"] = None,
        stream_reconnection_enabled: Optional[bool] = None,
        max_stream_reconnection_attempts: Optional[int] = None,
    ):
        """Initializes the Peal SDK client."""
        if environment is not None and base_url is None:
            base_url = environment
        _resolved_url = (
            base_url.value if isinstance(base_url, PealEnvironment) else base_url
        )
        super().__init__(
            base_url=_resolved_url,
            http_client=http_client,
            follow_redirects=follow_redirects,
            logger=logger,
        )
        self._workspaces: Any = None
        self._ads: Any = None
        self._analytics: Any = None
        self._posts: Any = None
        self._billing: Any = None
        self._capabilities: Any = None
        self._queues: Any = None
        self._connect_sessions: Any = None
        self._connections: Any = None
        self._reviews: Any = None
        self._media: Any = None
        self._profiles: Any = None
        self._webhooks: Any = None
        self.set_access_token(
            token if token is not None else os.environ.get("PEAL_API_KEY")
        )
        self._global_headers["X-PostHog-Session-Id"] = x_post_hog_session_id
        if httpx_client is not None:
            from .core.httpx_session import HttpxSession

            self.set_http_client(HttpxSession(httpx_client))
        self._custom_headers = headers
        self._given_base_url = base_url if isinstance(base_url, str) else None
        if headers:
            self.set_config(
                {
                    **self._service_config,
                    "additional_headers": {
                        **(self._service_config.get("additional_headers") or {}),
                        **headers,
                    },
                }
            )
        if timeout_ms is not None:
            warnings.warn(
                "`timeout_ms` is deprecated; use `timeout` (in seconds) instead.",
                DeprecationWarning,
                stacklevel=2,
            )
            timeout = timeout_ms / 1000 if timeout is None else timeout
        if timeout is None:
            timeout = 60
        self.set_timeout(timeout)
        if retry is not None:
            self.set_retry(retry)
        if stream_reconnection_enabled is not None:
            self.set_config(
                {
                    **self._service_config,
                    "stream_reconnection_enabled": stream_reconnection_enabled,
                }
            )
        if max_stream_reconnection_attempts is not None:
            self.set_config(
                {
                    **self._service_config,
                    "max_stream_reconnection_attempts": max_stream_reconnection_attempts,
                }
            )

    def set_base_url(self, base_url: Union[PealEnvironment, str]):
        """
        Sets the base URL for the whole SDK, including every resource client already built.

        Resource clients are built lazily and cached holding a COPY of the root's base URL, so the
        inherited setter -- which only rebinds the receiver -- left an already-materialised child
        routing to the old host. Switching environment after one call had built a child kept
        sending that child's requests to the previous server, silently and with no error. Each
        child forwards to its own sub-resources in turn.

        :param base_url: The base URL to be set, as a string or an PealEnvironment enum member.
        :return: The SDK instance.
        """
        super().set_base_url(base_url)
        if self._workspaces is not None:
            self._workspaces.set_base_url(base_url)
        if self._ads is not None:
            self._ads.set_base_url(base_url)
        if self._analytics is not None:
            self._analytics.set_base_url(base_url)
        if self._posts is not None:
            self._posts.set_base_url(base_url)
        if self._billing is not None:
            self._billing.set_base_url(base_url)
        if self._capabilities is not None:
            self._capabilities.set_base_url(base_url)
        if self._queues is not None:
            self._queues.set_base_url(base_url)
        if self._connect_sessions is not None:
            self._connect_sessions.set_base_url(base_url)
        if self._connections is not None:
            self._connections.set_base_url(base_url)
        if self._reviews is not None:
            self._reviews.set_base_url(base_url)
        if self._media is not None:
            self._media.set_base_url(base_url)
        if self._profiles is not None:
            self._profiles.set_base_url(base_url)
        if self._webhooks is not None:
            self._webhooks.set_base_url(base_url)

        return self

    def set_config(self, config: SdkConfig):
        """
        Sets service-level configuration for the whole SDK, including every resource client
        already built.

        Resource clients are built lazily and cached holding a reference to the root's config, and
        both this setter and `set_retry` REBIND `_service_config` rather than mutating it -- so a
        caller who touched a resource before reconfiguring the root got a silently stale child.
        The root wins: last writer overwrites, the same rule `set_base_url` and `set_timeout`
        follow, which keeps the root and its resources in exact agreement. Narrower scopes are
        untouched, because method-level config (`set_<method>_config`) and per-call
        `request_options` live in their own attributes and are never overwritten by this. Each
        child forwards to its own sub-resources in turn.

        :param SdkConfig config: Configuration dictionary to override SDK-level defaults.
        :return: The SDK instance.
        """
        super().set_config(config)
        if self._workspaces is not None:
            self._workspaces.set_config(config)
        if self._ads is not None:
            self._ads.set_config(config)
        if self._analytics is not None:
            self._analytics.set_config(config)
        if self._posts is not None:
            self._posts.set_config(config)
        if self._billing is not None:
            self._billing.set_config(config)
        if self._capabilities is not None:
            self._capabilities.set_config(config)
        if self._queues is not None:
            self._queues.set_config(config)
        if self._connect_sessions is not None:
            self._connect_sessions.set_config(config)
        if self._connections is not None:
            self._connections.set_config(config)
        if self._reviews is not None:
            self._reviews.set_config(config)
        if self._media is not None:
            self._media.set_config(config)
        if self._profiles is not None:
            self._profiles.set_config(config)
        if self._webhooks is not None:
            self._webhooks.set_config(config)

        return self

    def set_timeout(self, timeout: float):
        """
        Sets the timeout for the whole SDK, including every resource client already built.

        Resource clients are built lazily and cached with a COPY of the root's timeout baked into
        their request handler, so the inherited setter -- which only rebinds the receiver and
        rebuilds the receiver's handler -- left an already-materialised child on the old timeout.

        :param float timeout: The timeout (in seconds) to be set.
        :return: The SDK instance.
        """
        super().set_timeout(timeout)
        if self._workspaces is not None:
            self._workspaces.set_timeout(timeout)
        if self._ads is not None:
            self._ads.set_timeout(timeout)
        if self._analytics is not None:
            self._analytics.set_timeout(timeout)
        if self._posts is not None:
            self._posts.set_timeout(timeout)
        if self._billing is not None:
            self._billing.set_timeout(timeout)
        if self._capabilities is not None:
            self._capabilities.set_timeout(timeout)
        if self._queues is not None:
            self._queues.set_timeout(timeout)
        if self._connect_sessions is not None:
            self._connect_sessions.set_timeout(timeout)
        if self._connections is not None:
            self._connections.set_timeout(timeout)
        if self._reviews is not None:
            self._reviews.set_timeout(timeout)
        if self._media is not None:
            self._media.set_timeout(timeout)
        if self._profiles is not None:
            self._profiles.set_timeout(timeout)
        if self._webhooks is not None:
            self._webhooks.set_timeout(timeout)

        return self

    def set_http_client(self, http_client: Optional["HttpxSessionLike"]):
        """
        Sets a custom HTTP client for the whole SDK, including every resource client already
        built.

        Resource clients are built lazily and cached with a COPY of the root's http_client baked
        into their request handler, so the inherited setter -- which only rebinds the receiver and
        rebuilds the receiver's handler -- left an already-materialised child on the old client.

        :param http_client: A requests.Session-compatible client, used as-is. Pass None to fall
            back to the module-level requests API.
        :return: The SDK instance.
        """
        super().set_http_client(http_client)
        if self._workspaces is not None:
            self._workspaces.set_http_client(http_client)
        if self._ads is not None:
            self._ads.set_http_client(http_client)
        if self._analytics is not None:
            self._analytics.set_http_client(http_client)
        if self._posts is not None:
            self._posts.set_http_client(http_client)
        if self._billing is not None:
            self._billing.set_http_client(http_client)
        if self._capabilities is not None:
            self._capabilities.set_http_client(http_client)
        if self._queues is not None:
            self._queues.set_http_client(http_client)
        if self._connect_sessions is not None:
            self._connect_sessions.set_http_client(http_client)
        if self._connections is not None:
            self._connections.set_http_client(http_client)
        if self._reviews is not None:
            self._reviews.set_http_client(http_client)
        if self._media is not None:
            self._media.set_http_client(http_client)
        if self._profiles is not None:
            self._profiles.set_http_client(http_client)
        if self._webhooks is not None:
            self._webhooks.set_http_client(http_client)

        return self

    def set_follow_redirects(self, follow_redirects: bool):
        """
        Sets whether HTTP redirects (3xx responses) are followed automatically, for the whole
        SDK, including every resource client already built.

        :param bool follow_redirects: False to return a 3xx response as-is instead of following it.
        :return: The SDK instance.
        """
        super().set_follow_redirects(follow_redirects)
        if self._workspaces is not None:
            self._workspaces.set_follow_redirects(follow_redirects)
        if self._ads is not None:
            self._ads.set_follow_redirects(follow_redirects)
        if self._analytics is not None:
            self._analytics.set_follow_redirects(follow_redirects)
        if self._posts is not None:
            self._posts.set_follow_redirects(follow_redirects)
        if self._billing is not None:
            self._billing.set_follow_redirects(follow_redirects)
        if self._capabilities is not None:
            self._capabilities.set_follow_redirects(follow_redirects)
        if self._queues is not None:
            self._queues.set_follow_redirects(follow_redirects)
        if self._connect_sessions is not None:
            self._connect_sessions.set_follow_redirects(follow_redirects)
        if self._connections is not None:
            self._connections.set_follow_redirects(follow_redirects)
        if self._reviews is not None:
            self._reviews.set_follow_redirects(follow_redirects)
        if self._media is not None:
            self._media.set_follow_redirects(follow_redirects)
        if self._profiles is not None:
            self._profiles.set_follow_redirects(follow_redirects)
        if self._webhooks is not None:
            self._webhooks.set_follow_redirects(follow_redirects)

        return self

    def set_logging(self, logger: Optional[logging.Logger]):
        """
        Sets the logger requests/responses are written to, for the whole SDK, including every
        resource client already built.

        :param logger: A standard library logger. Pass None (the default) to disable logging.
            Authorization and Cookie header values are always redacted from logged output.
        :return: The SDK instance.
        """
        super().set_logging(logger)
        if self._workspaces is not None:
            self._workspaces.set_logging(logger)
        if self._ads is not None:
            self._ads.set_logging(logger)
        if self._analytics is not None:
            self._analytics.set_logging(logger)
        if self._posts is not None:
            self._posts.set_logging(logger)
        if self._billing is not None:
            self._billing.set_logging(logger)
        if self._capabilities is not None:
            self._capabilities.set_logging(logger)
        if self._queues is not None:
            self._queues.set_logging(logger)
        if self._connect_sessions is not None:
            self._connect_sessions.set_logging(logger)
        if self._connections is not None:
            self._connections.set_logging(logger)
        if self._reviews is not None:
            self._reviews.set_logging(logger)
        if self._media is not None:
            self._media.set_logging(logger)
        if self._profiles is not None:
            self._profiles.set_logging(logger)
        if self._webhooks is not None:
            self._webhooks.set_logging(logger)

        return self

    def set_access_token(self, access_token: Optional[Union[str, Callable[[], str]]]):
        """
        Sets the access token for the whole SDK, including every resource client already built.

        A child is constructed with a COPY of the root's default headers and is then cached, so
        the inherited setter -- which only mutates the receiver's own headers -- left an
        already-materialised child on the old token. Each child forwards to its own sub-resources
        in turn.

        :param access_token: The access token to be set.
        :return: The SDK instance.
        """
        super().set_access_token(access_token)
        if self._workspaces is not None:
            self._workspaces.set_access_token(access_token)
        if self._ads is not None:
            self._ads.set_access_token(access_token)
        if self._analytics is not None:
            self._analytics.set_access_token(access_token)
        if self._posts is not None:
            self._posts.set_access_token(access_token)
        if self._billing is not None:
            self._billing.set_access_token(access_token)
        if self._capabilities is not None:
            self._capabilities.set_access_token(access_token)
        if self._queues is not None:
            self._queues.set_access_token(access_token)
        if self._connect_sessions is not None:
            self._connect_sessions.set_access_token(access_token)
        if self._connections is not None:
            self._connections.set_access_token(access_token)
        if self._reviews is not None:
            self._reviews.set_access_token(access_token)
        if self._media is not None:
            self._media.set_access_token(access_token)
        if self._profiles is not None:
            self._profiles.set_access_token(access_token)
        if self._webhooks is not None:
            self._webhooks.set_access_token(access_token)

        return self

    @property
    def workspaces(self) -> "WorkspacesClient":
        """Lazily construct and return the workspaces resource client."""
        if self._workspaces is None:
            from .workspaces.client import WorkspacesClient

            _child = WorkspacesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._workspaces = _child
        return self._workspaces

    @property
    def ads(self) -> "AdsClient":
        """Lazily construct and return the ads resource client."""
        if self._ads is None:
            from .ads.client import AdsClient

            _child = AdsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._ads = _child
        return self._ads

    @property
    def analytics(self) -> "AnalyticsClient":
        """Lazily construct and return the analytics resource client."""
        if self._analytics is None:
            from .analytics.client import AnalyticsClient

            _child = AnalyticsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._analytics = _child
        return self._analytics

    @property
    def posts(self) -> "PostsClient":
        """Lazily construct and return the posts resource client."""
        if self._posts is None:
            from .posts.client import PostsClient

            _child = PostsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._posts = _child
        return self._posts

    @property
    def billing(self) -> "BillingClient":
        """Lazily construct and return the billing resource client."""
        if self._billing is None:
            from .billing.client import BillingClient

            _child = BillingClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._billing = _child
        return self._billing

    @property
    def capabilities(self) -> "CapabilitiesClient":
        """Lazily construct and return the capabilities resource client."""
        if self._capabilities is None:
            from .capabilities.client import CapabilitiesClient

            _child = CapabilitiesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._capabilities = _child
        return self._capabilities

    @property
    def queues(self) -> "QueuesClient":
        """Lazily construct and return the queues resource client."""
        if self._queues is None:
            from .queues.client import QueuesClient

            _child = QueuesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._queues = _child
        return self._queues

    @property
    def connect_sessions(self) -> "ConnectSessionsClient":
        """Lazily construct and return the connect_sessions resource client."""
        if self._connect_sessions is None:
            from .connect_sessions.client import ConnectSessionsClient

            _child = ConnectSessionsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._connect_sessions = _child
        return self._connect_sessions

    @property
    def connections(self) -> "ConnectionsClient":
        """Lazily construct and return the connections resource client."""
        if self._connections is None:
            from .connections.client import ConnectionsClient

            _child = ConnectionsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._connections = _child
        return self._connections

    @property
    def reviews(self) -> "ReviewsClient":
        """Lazily construct and return the reviews resource client."""
        if self._reviews is None:
            from .reviews.client import ReviewsClient

            _child = ReviewsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._reviews = _child
        return self._reviews

    @property
    def media(self) -> "MediaClient":
        """Lazily construct and return the media resource client."""
        if self._media is None:
            from .media.client import MediaClient

            _child = MediaClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._media = _child
        return self._media

    @property
    def profiles(self) -> "ProfilesClient":
        """Lazily construct and return the profiles resource client."""
        if self._profiles is None:
            from .profiles.client import ProfilesClient

            _child = ProfilesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._profiles = _child
        return self._profiles

    @property
    def webhooks(self) -> "WebhooksClient":
        """Lazily construct and return the webhooks resource client."""
        if self._webhooks is None:
            from .webhooks.client import WebhooksClient

            _child = WebhooksClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._webhooks = _child
        return self._webhooks

    @property
    def with_raw_response(self) -> "RawPeal":
        """
        Returns a raw-response client whose methods mirror this client's ROOT endpoints but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of the bare
        deserialized body. Resource clients expose their own `with_raw_response`.
        """
        return RawPeal(self)


class RawPeal:
    """
    Raw-response client for Peal's root endpoints.

    Each method delegates to the matching :class:`Peal` method and wraps the result in an
    ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and ``.headers``.
    A fully-grouped spec binds nothing to the root, so this is then a bare shell and the endpoints
    are reached through each resource client's own raw client.
    """

    def __init__(self, client: Peal):
        self._client = client


class AsyncPeal(Peal):
    """
    Async SDK client for Peal. Mirrors the sync client with awaitable endpoints and async
    resource accessors.
    """

    def __init__(
        self,
        *,
        token: Optional[Union[str, Callable[[], str]]] = None,
        x_post_hog_session_id: Optional[str] = None,
        base_url: Union[PealEnvironment, str, None] = None,
        environment: Optional[PealEnvironment] = None,
        headers: Optional[Dict[str, str]] = None,
        timeout: Optional[float] = None,
        timeout_ms: Optional[int] = None,
        http_client: Optional[requests.Session] = None,
        httpx_client: Optional[Any] = None,
        follow_redirects: bool = True,
        logger: Optional[logging.Logger] = None,
        retry: Optional["RetryConfig"] = None,
        stream_reconnection_enabled: Optional[bool] = None,
        max_stream_reconnection_attempts: Optional[int] = None,
        async_token: Optional[Callable[[], Awaitable[str]]] = None,
    ):
        """Initializes the async client; ``async_token`` is an async token supplier, used when ``token`` is unset."""
        if async_token is not None and token is None:
            token = async_token
        super().__init__(
            token=token,
            x_post_hog_session_id=x_post_hog_session_id,
            base_url=base_url,
            environment=environment,
            headers=headers,
            timeout=timeout,
            timeout_ms=timeout_ms,
            http_client=http_client,
            httpx_client=httpx_client,
            follow_redirects=follow_redirects,
            logger=logger,
            retry=retry,
            stream_reconnection_enabled=stream_reconnection_enabled,
            max_stream_reconnection_attempts=max_stream_reconnection_attempts,
        )

    @property
    def workspaces(self) -> "AsyncWorkspacesClient":
        """Lazily construct and return the async workspaces resource client."""
        if self._workspaces is None:
            from .workspaces.client import AsyncWorkspacesClient

            _child = AsyncWorkspacesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._workspaces = _child
        return self._workspaces

    @property
    def ads(self) -> "AsyncAdsClient":
        """Lazily construct and return the async ads resource client."""
        if self._ads is None:
            from .ads.client import AsyncAdsClient

            _child = AsyncAdsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._ads = _child
        return self._ads

    @property
    def analytics(self) -> "AsyncAnalyticsClient":
        """Lazily construct and return the async analytics resource client."""
        if self._analytics is None:
            from .analytics.client import AsyncAnalyticsClient

            _child = AsyncAnalyticsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._analytics = _child
        return self._analytics

    @property
    def posts(self) -> "AsyncPostsClient":
        """Lazily construct and return the async posts resource client."""
        if self._posts is None:
            from .posts.client import AsyncPostsClient

            _child = AsyncPostsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._posts = _child
        return self._posts

    @property
    def billing(self) -> "AsyncBillingClient":
        """Lazily construct and return the async billing resource client."""
        if self._billing is None:
            from .billing.client import AsyncBillingClient

            _child = AsyncBillingClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._billing = _child
        return self._billing

    @property
    def capabilities(self) -> "AsyncCapabilitiesClient":
        """Lazily construct and return the async capabilities resource client."""
        if self._capabilities is None:
            from .capabilities.client import AsyncCapabilitiesClient

            _child = AsyncCapabilitiesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._capabilities = _child
        return self._capabilities

    @property
    def queues(self) -> "AsyncQueuesClient":
        """Lazily construct and return the async queues resource client."""
        if self._queues is None:
            from .queues.client import AsyncQueuesClient

            _child = AsyncQueuesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._queues = _child
        return self._queues

    @property
    def connect_sessions(self) -> "AsyncConnectSessionsClient":
        """Lazily construct and return the async connect_sessions resource client."""
        if self._connect_sessions is None:
            from .connect_sessions.client import AsyncConnectSessionsClient

            _child = AsyncConnectSessionsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._connect_sessions = _child
        return self._connect_sessions

    @property
    def connections(self) -> "AsyncConnectionsClient":
        """Lazily construct and return the async connections resource client."""
        if self._connections is None:
            from .connections.client import AsyncConnectionsClient

            _child = AsyncConnectionsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._connections = _child
        return self._connections

    @property
    def reviews(self) -> "AsyncReviewsClient":
        """Lazily construct and return the async reviews resource client."""
        if self._reviews is None:
            from .reviews.client import AsyncReviewsClient

            _child = AsyncReviewsClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._reviews = _child
        return self._reviews

    @property
    def media(self) -> "AsyncMediaClient":
        """Lazily construct and return the async media resource client."""
        if self._media is None:
            from .media.client import AsyncMediaClient

            _child = AsyncMediaClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._media = _child
        return self._media

    @property
    def profiles(self) -> "AsyncProfilesClient":
        """Lazily construct and return the async profiles resource client."""
        if self._profiles is None:
            from .profiles.client import AsyncProfilesClient

            _child = AsyncProfilesClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._profiles = _child
        return self._profiles

    @property
    def webhooks(self) -> "AsyncWebhooksClient":
        """Lazily construct and return the async webhooks resource client."""
        if self._webhooks is None:
            from .webhooks.client import AsyncWebhooksClient

            _child = AsyncWebhooksClient(base_url=self.base_url)
            _child._default_headers = self._default_headers.copy()
            _child._global_headers = self._global_headers
            _child._timeout = self._timeout
            _child._http_client = self._http_client
            _child._follow_redirects = self._follow_redirects
            _child._logger = self._logger
            _child._service_config = self._service_config
            _child._update_request_handler()
            self._webhooks = _child
        return self._webhooks

    @property
    def with_raw_response(self) -> "AsyncRawPeal":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this client's ROOT endpoints but
        return ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawPeal(self)


class AsyncRawPeal:
    """
    Async raw-response client for AsyncPeal's root endpoints.
    """

    def __init__(self, client: AsyncPeal):
        self._client = client
