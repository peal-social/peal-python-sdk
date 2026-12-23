from typing import Any, Optional, cast as _typing_cast, List, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types.utils.base_model import build_request_model
from ..types import (
    ApiBadRequestErrorEncoded,
    ApiConflictErrorEncoded,
    ApiForbiddenErrorEncoded,
    ApiNotFoundErrorEncoded,
    ApiServiceUnavailableErrorEncoded,
    ApiUnauthorizedErrorEncoded,
    CreateConnectSessionRequest,
    CreateConnectSessionRequestCredentialsMode,
    CreateConnectSessionsResponse,
    FinalizeConnectSessionRequest,
    FinalizeConnectSessionsResponse,
    GetConnectSessionsResponse,
    SocialPlatform,
)
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import PealEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class ConnectSessionsClient(BaseService):
    """
    Fern-style resource client for ConnectSessionsClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._create_config: SdkConfig = {}
        self._get_config: SdkConfig = {}
        self._finalize_config: SdkConfig = {}

    def set_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._create_config = config
        return self

    def set_get_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_config = config
        return self

    def set_finalize_config(self, config: SdkConfig):
        """
        Sets method-level configuration for finalize.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._finalize_config = config
        return self

    @property
    def with_raw_response(self) -> "RawConnectSessionsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawConnectSessionsClient(self)

    @cast_models
    def create(
        self,
        *,
        platform: SocialPlatform,
        profile_id: str,
        redirect_url: str,
        credentials_mode: Optional[
            CreateConnectSessionRequestCredentialsMode
        ] = SENTINEL,
        headless: Optional[bool] = SENTINEL,
        scopes: Optional[List[str]] = SENTINEL,
        ttl_seconds: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CreateConnectSessionsResponse:
        """
        Creates a link where one of your customers can connect a social account. It covers one platform and works once.

        Parameters
        ----------
        platform : SocialPlatform
            One of the 8 social publishing networks natively supported by Peal.

        profile_id : str

        redirect_url : str

        credentials_mode : typing.Optional[CreateConnectSessionRequestCredentialsMode]

        headless : typing.Optional[bool]

        scopes : typing.Optional[typing.Sequence[str]]

        ttl_seconds : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateConnectSessionsResponse
            Success

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.connect_sessions.create(
            platform="linkedin",
            profile_id="profileId",
            redirect_url="redirectUrl",
        )
        """

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = build_request_model(
            CreateConnectSessionRequest,
            platform=platform,
            profile_id=profile_id,
            redirect_url=redirect_url,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "credentials_mode": credentials_mode,
                        "headless": headless,
                        "scopes": scopes,
                        "ttl_seconds": ttl_seconds,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(CreateConnectSessionRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/connect-sessions",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .add_error(400, ApiBadRequestErrorEncoded)
            .add_error(404, ApiNotFoundErrorEncoded)
            .add_error(409, ApiConflictErrorEncoded)
            .add_error(503, ApiServiceUnavailableErrorEncoded)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            CreateConnectSessionsResponse,
            (
                None
                if response in (b"", "")
                else (
                    CreateConnectSessionsResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CreateConnectSessionsResponse, response)
                )
            ),
        )

    @cast_models
    def get(
        self, session_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> GetConnectSessionsResponse:
        """
        Returns a connect session's status, so you can tell whether the customer finished.

        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetConnectSessionsResponse
            Success

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.connect_sessions.get(
            session_id="sessionId",
        )
        """

        Validator(str).validate(session_id, "session_id")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/connect-sessions/{{sessionId}}",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .add_path("sessionId", session_id)
            .add_error(400, ApiBadRequestErrorEncoded)
            .add_error(404, ApiNotFoundErrorEncoded)
            .add_error(409, ApiConflictErrorEncoded)
            .add_error(503, ApiServiceUnavailableErrorEncoded)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            GetConnectSessionsResponse,
            (
                None
                if response in (b"", "")
                else (
                    GetConnectSessionsResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(GetConnectSessionsResponse, response)
                )
            ),
        )

    @cast_models
    def finalize(
        self,
        session_id: str,
        *,
        selected_account_ids: List[str],
        request_options: Optional[RequestOptions] = None,
    ) -> FinalizeConnectSessionsResponse:
        """
        Completes a session by choosing which connected accounts to keep. The accounts have to be connected first.

        Parameters
        ----------
        session_id : str

        selected_account_ids : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FinalizeConnectSessionsResponse
            Success

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.connect_sessions.finalize(
            session_id="sessionId",
            selected_account_ids=[
                "selectedAccountIds"
            ],
        )
        """

        Validator(str).validate(session_id, "session_id")

        resolved_config = self._get_resolved_config(
            self._finalize_config, request_options
        )

        request_body = build_request_model(
            FinalizeConnectSessionRequest, selected_account_ids=selected_account_ids
        )
        Validator(FinalizeConnectSessionRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/connect-sessions/{{sessionId}}/finalize",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .add_path("sessionId", session_id)
            .add_error(400, ApiBadRequestErrorEncoded)
            .add_error(404, ApiNotFoundErrorEncoded)
            .add_error(409, ApiConflictErrorEncoded)
            .add_error(503, ApiServiceUnavailableErrorEncoded)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            FinalizeConnectSessionsResponse,
            (
                None
                if response in (b"", "")
                else (
                    FinalizeConnectSessionsResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(FinalizeConnectSessionsResponse, response)
                )
            ),
        )


class RawConnectSessionsClient:
    """
    Raw-response client for ConnectSessionsClient.

    Each method delegates to the matching :class:`ConnectSessionsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: ConnectSessionsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def create(
        self,
        *,
        platform: SocialPlatform,
        profile_id: str,
        redirect_url: str,
        credentials_mode: Optional[
            CreateConnectSessionRequestCredentialsMode
        ] = SENTINEL,
        headless: Optional[bool] = SENTINEL,
        scopes: Optional[List[str]] = SENTINEL,
        ttl_seconds: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateConnectSessionsResponse]:
        data = ConnectSessionsClient.create(
            self._client,
            platform=platform,
            profile_id=profile_id,
            redirect_url=redirect_url,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "credentials_mode": credentials_mode,
                        "headless": headless,
                        "scopes": scopes,
                        "ttl_seconds": ttl_seconds,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get(
        self, session_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[GetConnectSessionsResponse]:
        data = ConnectSessionsClient.get(
            self._client, session_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def finalize(
        self,
        session_id: str,
        *,
        selected_account_ids: List[str],
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[FinalizeConnectSessionsResponse]:
        data = ConnectSessionsClient.finalize(
            self._client,
            session_id,
            selected_account_ids=selected_account_ids,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncConnectSessionsClient(ConnectSessionsClient):
    """
    Async wrapper for ConnectSessionsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawConnectSessionsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawConnectSessionsClient(self)

    def create(  # type: ignore[override]
        self,
        *,
        platform: SocialPlatform,
        profile_id: str,
        redirect_url: str,
        credentials_mode: Optional[
            CreateConnectSessionRequestCredentialsMode
        ] = SENTINEL,
        headless: Optional[bool] = SENTINEL,
        scopes: Optional[List[str]] = SENTINEL,
        ttl_seconds: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CreateConnectSessionsResponse]:
        """
        Creates a link where one of your customers can connect a social account. It covers one platform and works once.

        Parameters
        ----------
        platform : SocialPlatform
            One of the 8 social publishing networks natively supported by Peal.

        profile_id : str

        redirect_url : str

        credentials_mode : typing.Optional[CreateConnectSessionRequestCredentialsMode]

        headless : typing.Optional[bool]

        scopes : typing.Optional[typing.Sequence[str]]

        ttl_seconds : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateConnectSessionsResponse
            Success

        Examples
        --------
        import asyncio

        from peal_social import AsyncPeal
        from peal_social.environment import PealEnvironment

        client = AsyncPeal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.connect_sessions.create(
                platform="linkedin",
                profile_id="profileId",
                redirect_url="redirectUrl",
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            platform=platform,
            profile_id=profile_id,
            redirect_url=redirect_url,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "credentials_mode": credentials_mode,
                        "headless": headless,
                        "scopes": scopes,
                        "ttl_seconds": ttl_seconds,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get(  # type: ignore[override]
        self, session_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[GetConnectSessionsResponse]:
        """
        Returns a connect session's status, so you can tell whether the customer finished.

        Parameters
        ----------
        session_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetConnectSessionsResponse
            Success

        Examples
        --------
        import asyncio

        from peal_social import AsyncPeal
        from peal_social.environment import PealEnvironment

        client = AsyncPeal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.connect_sessions.get(
                session_id="sessionId",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(session_id, request_options=request_options)

    def finalize(  # type: ignore[override]
        self,
        session_id: str,
        *,
        selected_account_ids: List[str],
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[FinalizeConnectSessionsResponse]:
        """
        Completes a session by choosing which connected accounts to keep. The accounts have to be connected first.

        Parameters
        ----------
        session_id : str

        selected_account_ids : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FinalizeConnectSessionsResponse
            Success

        Examples
        --------
        import asyncio

        from peal_social import AsyncPeal
        from peal_social.environment import PealEnvironment

        client = AsyncPeal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.connect_sessions.finalize(
                session_id="sessionId",
                selected_account_ids=[
                    "selectedAccountIds"
                ],
            )


        asyncio.run(main())
        """
        return to_async(super().finalize)(
            session_id,
            selected_account_ids=selected_account_ids,
            request_options=request_options,
        )


class AsyncRawConnectSessionsClient:
    """
    Async raw-response client for AsyncConnectSessionsClient.
    """

    def __init__(self, client: AsyncConnectSessionsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def create(
        self,
        *,
        platform: SocialPlatform,
        profile_id: str,
        redirect_url: str,
        credentials_mode: Optional[
            CreateConnectSessionRequestCredentialsMode
        ] = SENTINEL,
        headless: Optional[bool] = SENTINEL,
        scopes: Optional[List[str]] = SENTINEL,
        ttl_seconds: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateConnectSessionsResponse]:
        data = await AsyncConnectSessionsClient.create(
            self._client,
            platform=platform,
            profile_id=profile_id,
            redirect_url=redirect_url,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "credentials_mode": credentials_mode,
                        "headless": headless,
                        "scopes": scopes,
                        "ttl_seconds": ttl_seconds,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get(
        self, session_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[GetConnectSessionsResponse]:
        data = await AsyncConnectSessionsClient.get(
            self._client, session_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def finalize(
        self,
        session_id: str,
        *,
        selected_account_ids: List[str],
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[FinalizeConnectSessionsResponse]:
        data = await AsyncConnectSessionsClient.finalize(
            self._client,
            session_id,
            selected_account_ids=selected_account_ids,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
