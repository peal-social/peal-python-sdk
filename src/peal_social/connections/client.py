from typing import Any, Optional, cast as _typing_cast, Generator, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types.utils.base_model import build_request_model
from ..types.set_x_analytics_opt_in_unprocessable_entity_response import (
    SetXAnalyticsOptInUnprocessableEntityResponse_adapter,
)
from ..types.set_x_analytics_opt_in_forbidden_response import (
    SetXAnalyticsOptInForbiddenResponse_adapter,
)
from ..types.revoke_connect_link_unprocessable_entity_response import (
    RevokeConnectLinkUnprocessableEntityResponse_adapter,
)
from ..types.revoke_connect_link_forbidden_response import (
    RevokeConnectLinkForbiddenResponse_adapter,
)
from ..types.disconnect_unprocessable_entity_response import (
    DisconnectUnprocessableEntityResponse_adapter,
)
from ..types.disconnect_forbidden_response import DisconnectForbiddenResponse_adapter
from ..types.create_connect_link_unprocessable_entity_response import (
    CreateConnectLinkUnprocessableEntityResponse_adapter,
)
from ..types.create_connect_link_forbidden_response import (
    CreateConnectLinkForbiddenResponse_adapter,
)
from ..types.connect_unprocessable_entity_response import (
    ConnectUnprocessableEntityResponse_adapter,
)
from ..types.connect_forbidden_response import ConnectForbiddenResponse_adapter
from ..types import (
    ApiBadRequestErrorEncoded,
    ApiConflictErrorEncoded,
    ApiForbiddenErrorEncoded,
    ApiNotFoundErrorEncoded,
    ApiServiceUnavailableErrorEncoded,
    ApiUnauthorizedErrorEncoded,
    BlueskyAppPasswordConnectRequest,
    CommandReceipt,
    ConnectBlueskyAppPasswordConnectionsResponse,
    ConnectForbiddenResponse,
    ConnectSocialAccountRequest,
    ConnectSocialAccountResponse,
    ConnectUnprocessableEntityResponse,
    ConsistencyMode,
    ConsistencyTimeoutEncoded,
    CreateConnectLinkForbiddenResponse,
    CreateConnectLinkRequest,
    CreateConnectLinkResponse,
    CreateConnectLinkUnprocessableEntityResponse,
    DisconnectForbiddenResponse,
    DisconnectSocialAccountRequest,
    DisconnectUnprocessableEntityResponse,
    ForbiddenEncoded,
    GetConnectionsResponse,
    NotSignedInEncoded,
    RevokeConnectLinkForbiddenResponse,
    RevokeConnectLinkRequest,
    RevokeConnectLinkUnprocessableEntityResponse,
    SetXAnalyticsOptInForbiddenResponse,
    SetXAnalyticsOptInRequest,
    SetXAnalyticsOptInUnprocessableEntityResponse,
    WatchConnectionsResponse,
)
from ..requests.set_x_analytics_opt_in_input_params import SetXAnalyticsOptInInputParams
from ..requests.revoke_connect_link_input_params import RevokeConnectLinkInputParams
from ..requests.disconnect_social_account_input_params import (
    DisconnectSocialAccountInputParams,
)
from ..requests.create_connect_link_input_params import CreateConnectLinkInputParams
from ..requests.connect_social_account_input_params import (
    ConnectSocialAccountInputParams,
)
from ..net.transport.stream import Stream, iter_stream_events
from ..net.transport.serializer import Serializer
from ..net.transport.response import deserialize_sse_event
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import PealEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable, AsyncGenerator
from ..net.transport.stream import AsyncStream
import asyncio
import threading


class ConnectionsClient(BaseService):
    """
    Fern-style resource client for ConnectionsClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._connect_bluesky_app_password_config: SdkConfig = {}
        self._connect_config: SdkConfig = {}
        self._create_connect_link_config: SdkConfig = {}
        self._disconnect_config: SdkConfig = {}
        self._revoke_connect_link_config: SdkConfig = {}
        self._set_x_analytics_opt_in_config: SdkConfig = {}
        self._get_config: SdkConfig = {}
        self._watch_config: SdkConfig = {}

    def set_connect_bluesky_app_password_config(self, config: SdkConfig):
        """
        Sets method-level configuration for connect_bluesky_app_password.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._connect_bluesky_app_password_config = config
        return self

    def set_connect_config(self, config: SdkConfig):
        """
        Sets method-level configuration for connect.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._connect_config = config
        return self

    def set_create_connect_link_config(self, config: SdkConfig):
        """
        Sets method-level configuration for create_connect_link.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._create_connect_link_config = config
        return self

    def set_disconnect_config(self, config: SdkConfig):
        """
        Sets method-level configuration for disconnect.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._disconnect_config = config
        return self

    def set_revoke_connect_link_config(self, config: SdkConfig):
        """
        Sets method-level configuration for revoke_connect_link.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._revoke_connect_link_config = config
        return self

    def set_set_x_analytics_opt_in_config(self, config: SdkConfig):
        """
        Sets method-level configuration for set_x_analytics_opt_in.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._set_x_analytics_opt_in_config = config
        return self

    def set_get_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_config = config
        return self

    def set_watch_config(self, config: SdkConfig):
        """
        Sets method-level configuration for watch.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._watch_config = config
        return self

    @property
    def with_raw_response(self) -> "RawConnectionsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawConnectionsClient(self)

    @cast_models
    def connect_bluesky_app_password(
        self,
        *,
        app_password: str,
        identifier: str,
        profile_id: Optional[str] = SENTINEL,
        service_url: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ConnectBlueskyAppPasswordConnectionsResponse:
        """
        Connects a Bluesky account with its handle and an app password. Peal stores the password encrypted.

        Parameters
        ----------
        app_password : str

        identifier : str

        profile_id : typing.Optional[str]

        service_url : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConnectBlueskyAppPasswordConnectionsResponse
            Success

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.connections.connect_bluesky_app_password(
            app_password="appPassword",
            identifier="identifier",
        )
        """

        resolved_config = self._get_resolved_config(
            self._connect_bluesky_app_password_config, request_options
        )

        request_body = build_request_model(
            BlueskyAppPasswordConnectRequest,
            app_password=app_password,
            identifier=identifier,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "profile_id": profile_id,
                        "service_url": service_url,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(BlueskyAppPasswordConnectRequest).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/connections/bluesky/app-password",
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
            ConnectBlueskyAppPasswordConnectionsResponse,
            (
                None
                if response in (b"", "")
                else (
                    ConnectBlueskyAppPasswordConnectionsResponse.model_validate(
                        response
                    )
                    if should_validate_response(resolved_config)
                    else construct_lenient(
                        ConnectBlueskyAppPasswordConnectionsResponse, response
                    )
                )
            ),
        )

    @cast_models
    def connect(
        self,
        *,
        input: ConnectSocialAccountInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ConnectSocialAccountResponse:
        """
        Adds a social account. The Peal app calls this for you after sign-in on the network. To connect accounts from your own product, use connect sessions.

        Parameters
        ----------
        input : ConnectSocialAccountInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConnectSocialAccountResponse
            Command accepted and committed to the event log.

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.connections.connect(
            input={
                "display_name": "displayName",
                "external_account_id": "externalAccountId",
                "handle": "handle",
                "login_kind": "instagramLogin",
                "platform": "linkedin",
                "social_account_id": "socialAccountId",
                "token_expires_at": "tokenExpiresAt",
                "vault_ref": "vaultRef",
                "workspace_id": "workspaceId"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._connect_config, request_options
        )

        request_body = build_request_model(
            ConnectSocialAccountRequest,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(ConnectSocialAccountRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/ConnectSocialAccount",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ConnectSocialAccountResponse,
            (
                None
                if response in (b"", "")
                else (
                    ConnectSocialAccountResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ConnectSocialAccountResponse, response)
                )
            ),
        )

    @cast_models
    def create_connect_link(
        self,
        *,
        input: CreateConnectLinkInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CreateConnectLinkResponse:
        """
        Creates a link where a client can connect their accounts to your workspace without a Peal login.

        Parameters
        ----------
        input : CreateConnectLinkInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateConnectLinkResponse
            Command accepted and committed to the event log.

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.connections.create_connect_link(
            command_id="cmd_connect_link_01",
            input={
                "allowed_ad_networks": [
                    "meta"
                ],
                "allowed_platforms": [
                    "linkedin",
                    "instagram",
                    "tiktok"
                ],
                "connect_link_id": "lnk_northstar_q4",
                "expires_at": "2026-12-30T23:59:59.000Z",
                "label": "Northstar Q4 Client Onboarding",
                "max_uses": 5,
                "token_digest": "sha256_demo_digest_northstar_q4",
                "workspace_id": "ws_northstar"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._create_connect_link_config, request_options
        )

        request_body = build_request_model(
            CreateConnectLinkRequest,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(CreateConnectLinkRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/CreateConnectLink",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            CreateConnectLinkResponse,
            (
                None
                if response in (b"", "")
                else (
                    CreateConnectLinkResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CreateConnectLinkResponse, response)
                )
            ),
        )

    @cast_models
    def disconnect(
        self,
        *,
        input: DisconnectSocialAccountInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CommandReceipt:
        """
        Disconnects a social account and deletes its stored access. Posts that are already live stay up.

        Parameters
        ----------
        input : DisconnectSocialAccountInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CommandReceipt
            Command accepted and committed to the event log.

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.connections.disconnect(
            input={
                "social_account_id": "socialAccountId",
                "workspace_id": "workspaceId"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._disconnect_config, request_options
        )

        request_body = build_request_model(
            DisconnectSocialAccountRequest,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(DisconnectSocialAccountRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/DisconnectSocialAccount",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            CommandReceipt,
            (
                None
                if response in (b"", "")
                else (
                    CommandReceipt.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CommandReceipt, response)
                )
            ),
        )

    @cast_models
    def revoke_connect_link(
        self,
        *,
        input: RevokeConnectLinkInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CommandReceipt:
        """
        Turns off a client connect link. Accounts it already connected stay connected.

        Parameters
        ----------
        input : RevokeConnectLinkInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CommandReceipt
            Command accepted and committed to the event log.

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.connections.revoke_connect_link(
            input={
                "connect_link_id": "connectLinkId",
                "workspace_id": "workspaceId"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._revoke_connect_link_config, request_options
        )

        request_body = build_request_model(
            RevokeConnectLinkRequest,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(RevokeConnectLinkRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/RevokeConnectLink",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            CommandReceipt,
            (
                None
                if response in (b"", "")
                else (
                    CommandReceipt.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CommandReceipt, response)
                )
            ),
        )

    @cast_models
    def set_x_analytics_opt_in(
        self,
        *,
        input: SetXAnalyticsOptInInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CommandReceipt:
        """
        Turns stats on or off for one X account. X charges $0.005 for each read, so they're off by default.

        Parameters
        ----------
        input : SetXAnalyticsOptInInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CommandReceipt
            Command accepted and committed to the event log.

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.connections.set_x_analytics_opt_in(
            input={
                "enabled": False,
                "social_account_id": "socialAccountId",
                "workspace_id": "workspaceId"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._set_x_analytics_opt_in_config, request_options
        )

        request_body = build_request_model(
            SetXAnalyticsOptInRequest,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(SetXAnalyticsOptInRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/SetXAnalyticsOptIn",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            CommandReceipt,
            (
                None
                if response in (b"", "")
                else (
                    CommandReceipt.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CommandReceipt, response)
                )
            ),
        )

    @cast_models
    def get(
        self,
        key: str,
        *,
        stream: Optional[str] = SENTINEL,
        version: Optional[int] = SENTINEL,
        sig: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> GetConnectionsResponse:
        """
        Returns connected social accounts with their status, and active client connect links.

        Parameters
        ----------
        key : str
            Your workspace's ID, such as `ws_northstar`.

        stream : typing.Optional[str]
            The `stream` from a write's receipt. Send it with `version` to be sure the result includes that write.

        version : typing.Optional[int]
            The `version` from a write's receipt.

        sig : typing.Optional[str]
            The `sig` from a write's receipt, if it has one.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetConnectionsResponse
            Success

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.connections.get(
            key="key",
            stream="stream",
            version=8,
            sig="sig",
        )
        """

        Validator(str).validate(key, "key")
        Validator(str).is_optional().is_nullable().validate(stream, "stream")
        Validator(int).is_optional().is_nullable().validate(version, "version")
        Validator(str).is_optional().is_nullable().validate(sig, "sig")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/WorkspaceConnections/{{key}}",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .add_path("key", key)
            .add_query("stream", stream)
            .add_query("version", version)
            .add_query("sig", sig)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            GetConnectionsResponse,
            (
                None
                if response in (b"", "")
                else (
                    GetConnectionsResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(GetConnectionsResponse, response)
                )
            ),
        )

    @cast_models
    def watch(
        self, key: str, *, request_options: Optional[RequestOptions] = None
    ) -> Stream[WatchConnectionsResponse]:
        """
        Sends the current connections, then again whenever one is added, removed, or needs reconnecting.

        Parameters
        ----------
        key : str
            Your workspace's ID, such as `ws_northstar`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Stream[WatchConnectionsResponse]
            Success

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        response = client.connections.watch(
            key="key",
        )
        for chunk in response:
            print(chunk)
        """

        Validator(str).validate(key, "key")

        resolved_config = self._get_resolved_config(self._watch_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/WorkspaceConnections/{{key}}/watch",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .add_header("Accept", "text/event-stream")
            .add_path("key", key)
            .serialize()
            .set_method("GET")
        )

        def _frames():
            for response, status, content in self.stream_request(serialized_request):
                yield (
                    response,
                    (
                        deserialize_sse_event(
                            WatchConnectionsResponse.model_validate, response
                        )
                        if should_validate_response(resolved_config)
                        else deserialize_sse_event(
                            lambda payload: construct_lenient(
                                WatchConnectionsResponse, payload
                            ),
                            response,
                        )
                    ),
                )

        return Stream(events=lambda: iter_stream_events(_frames(), sse=True))


class RawConnectionsClient:
    """
    Raw-response client for ConnectionsClient.

    Each method delegates to the matching :class:`ConnectionsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: ConnectionsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def connect_bluesky_app_password(
        self,
        *,
        app_password: str,
        identifier: str,
        profile_id: Optional[str] = SENTINEL,
        service_url: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ConnectBlueskyAppPasswordConnectionsResponse]:
        data = ConnectionsClient.connect_bluesky_app_password(
            self._client,
            app_password=app_password,
            identifier=identifier,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "profile_id": profile_id,
                        "service_url": service_url,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def connect(
        self,
        *,
        input: ConnectSocialAccountInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ConnectSocialAccountResponse]:
        data = ConnectionsClient.connect(
            self._client,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def create_connect_link(
        self,
        *,
        input: CreateConnectLinkInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateConnectLinkResponse]:
        data = ConnectionsClient.create_connect_link(
            self._client,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def disconnect(
        self,
        *,
        input: DisconnectSocialAccountInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = ConnectionsClient.disconnect(
            self._client,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def revoke_connect_link(
        self,
        *,
        input: RevokeConnectLinkInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = ConnectionsClient.revoke_connect_link(
            self._client,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def set_x_analytics_opt_in(
        self,
        *,
        input: SetXAnalyticsOptInInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = ConnectionsClient.set_x_analytics_opt_in(
            self._client,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get(
        self,
        key: str,
        *,
        stream: Optional[str] = SENTINEL,
        version: Optional[int] = SENTINEL,
        sig: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetConnectionsResponse]:
        data = ConnectionsClient.get(
            self._client,
            key,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "stream": stream,
                        "version": version,
                        "sig": sig,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def watch(
        self, key: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[Stream[WatchConnectionsResponse]]:
        _call_client = self._client._for_one_call()
        data = ConnectionsClient.watch(
            _call_client, key, request_options=request_options
        )
        return HttpResponse(
            data=data, response_source=lambda: _call_client._last_response
        )


class AsyncConnectionsClient(ConnectionsClient):
    """
    Async wrapper for ConnectionsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawConnectionsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawConnectionsClient(self)

    def connect_bluesky_app_password(  # type: ignore[override]
        self,
        *,
        app_password: str,
        identifier: str,
        profile_id: Optional[str] = SENTINEL,
        service_url: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ConnectBlueskyAppPasswordConnectionsResponse]:
        """
        Connects a Bluesky account with its handle and an app password. Peal stores the password encrypted.

        Parameters
        ----------
        app_password : str

        identifier : str

        profile_id : typing.Optional[str]

        service_url : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConnectBlueskyAppPasswordConnectionsResponse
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
            await client.connections.connect_bluesky_app_password(
                app_password="appPassword",
                identifier="identifier",
            )


        asyncio.run(main())
        """
        return to_async(super().connect_bluesky_app_password)(
            app_password=app_password,
            identifier=identifier,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "profile_id": profile_id,
                        "service_url": service_url,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def connect(  # type: ignore[override]
        self,
        *,
        input: ConnectSocialAccountInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ConnectSocialAccountResponse]:
        """
        Adds a social account. The Peal app calls this for you after sign-in on the network. To connect accounts from your own product, use connect sessions.

        Parameters
        ----------
        input : ConnectSocialAccountInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConnectSocialAccountResponse
            Command accepted and committed to the event log.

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
            await client.connections.connect(
                input={
                    "display_name": "displayName",
                    "external_account_id": "externalAccountId",
                    "handle": "handle",
                    "login_kind": "instagramLogin",
                    "platform": "linkedin",
                    "social_account_id": "socialAccountId",
                    "token_expires_at": "tokenExpiresAt",
                    "vault_ref": "vaultRef",
                    "workspace_id": "workspaceId"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().connect)(
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def create_connect_link(  # type: ignore[override]
        self,
        *,
        input: CreateConnectLinkInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CreateConnectLinkResponse]:
        """
        Creates a link where a client can connect their accounts to your workspace without a Peal login.

        Parameters
        ----------
        input : CreateConnectLinkInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateConnectLinkResponse
            Command accepted and committed to the event log.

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
            await client.connections.create_connect_link(
                command_id="cmd_connect_link_01",
                input={
                    "allowed_ad_networks": [
                        "meta"
                    ],
                    "allowed_platforms": [
                        "linkedin",
                        "instagram",
                        "tiktok"
                    ],
                    "connect_link_id": "lnk_northstar_q4",
                    "expires_at": "2026-12-30T23:59:59.000Z",
                    "label": "Northstar Q4 Client Onboarding",
                    "max_uses": 5,
                    "token_digest": "sha256_demo_digest_northstar_q4",
                    "workspace_id": "ws_northstar"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().create_connect_link)(
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def disconnect(  # type: ignore[override]
        self,
        *,
        input: DisconnectSocialAccountInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CommandReceipt]:
        """
        Disconnects a social account and deletes its stored access. Posts that are already live stay up.

        Parameters
        ----------
        input : DisconnectSocialAccountInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CommandReceipt
            Command accepted and committed to the event log.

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
            await client.connections.disconnect(
                input={
                    "social_account_id": "socialAccountId",
                    "workspace_id": "workspaceId"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().disconnect)(
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def revoke_connect_link(  # type: ignore[override]
        self,
        *,
        input: RevokeConnectLinkInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CommandReceipt]:
        """
        Turns off a client connect link. Accounts it already connected stay connected.

        Parameters
        ----------
        input : RevokeConnectLinkInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CommandReceipt
            Command accepted and committed to the event log.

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
            await client.connections.revoke_connect_link(
                input={
                    "connect_link_id": "connectLinkId",
                    "workspace_id": "workspaceId"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().revoke_connect_link)(
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def set_x_analytics_opt_in(  # type: ignore[override]
        self,
        *,
        input: SetXAnalyticsOptInInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CommandReceipt]:
        """
        Turns stats on or off for one X account. X charges $0.005 for each read, so they're off by default.

        Parameters
        ----------
        input : SetXAnalyticsOptInInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CommandReceipt
            Command accepted and committed to the event log.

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
            await client.connections.set_x_analytics_opt_in(
                input={
                    "enabled": False,
                    "social_account_id": "socialAccountId",
                    "workspace_id": "workspaceId"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().set_x_analytics_opt_in)(
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get(  # type: ignore[override]
        self,
        key: str,
        *,
        stream: Optional[str] = SENTINEL,
        version: Optional[int] = SENTINEL,
        sig: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[GetConnectionsResponse]:
        """
        Returns connected social accounts with their status, and active client connect links.

        Parameters
        ----------
        key : str
            Your workspace's ID, such as `ws_northstar`.

        stream : typing.Optional[str]
            The `stream` from a write's receipt. Send it with `version` to be sure the result includes that write.

        version : typing.Optional[int]
            The `version` from a write's receipt.

        sig : typing.Optional[str]
            The `sig` from a write's receipt, if it has one.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetConnectionsResponse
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
            await client.connections.get(
                key="key",
                stream="stream",
                version=8,
                sig="sig",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(
            key,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "stream": stream,
                        "version": version,
                        "sig": sig,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def watch(  # type: ignore[override]
        self, key: str, *, request_options: Optional[RequestOptions] = None
    ) -> AsyncStream[WatchConnectionsResponse]:
        """
        Sends the current connections, then again whenever one is added, removed, or needs reconnecting.

        Parameters
        ----------
        key : str
            Your workspace's ID, such as `ws_northstar`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncStream[WatchConnectionsResponse]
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
            async for chunk in client.connections.watch(
                key="key",
            ):
                print(chunk)


        asyncio.run(main())
        """
        sync_stream = super().watch(key, request_options=request_options)

        async def _events():
            sync_events = sync_stream.with_metadata()
            exhausted = object()
            closing = threading.Event()

            def pull():
                try:
                    return next(sync_events, exhausted)
                finally:
                    if closing.is_set():
                        sync_events.close()

            try:
                while True:
                    event = await asyncio.to_thread(pull)
                    if event is exhausted:
                        return
                    yield event
            finally:
                closing.set()
                try:
                    sync_events.close()
                except ValueError as error:
                    if "already executing" not in str(error):
                        raise

        return AsyncStream(events=_events)


class AsyncRawConnectionsClient:
    """
    Async raw-response client for AsyncConnectionsClient.
    """

    def __init__(self, client: AsyncConnectionsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def connect_bluesky_app_password(
        self,
        *,
        app_password: str,
        identifier: str,
        profile_id: Optional[str] = SENTINEL,
        service_url: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ConnectBlueskyAppPasswordConnectionsResponse]:
        data = await AsyncConnectionsClient.connect_bluesky_app_password(
            self._client,
            app_password=app_password,
            identifier=identifier,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "profile_id": profile_id,
                        "service_url": service_url,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def connect(
        self,
        *,
        input: ConnectSocialAccountInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ConnectSocialAccountResponse]:
        data = await AsyncConnectionsClient.connect(
            self._client,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def create_connect_link(
        self,
        *,
        input: CreateConnectLinkInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateConnectLinkResponse]:
        data = await AsyncConnectionsClient.create_connect_link(
            self._client,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def disconnect(
        self,
        *,
        input: DisconnectSocialAccountInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = await AsyncConnectionsClient.disconnect(
            self._client,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def revoke_connect_link(
        self,
        *,
        input: RevokeConnectLinkInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = await AsyncConnectionsClient.revoke_connect_link(
            self._client,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def set_x_analytics_opt_in(
        self,
        *,
        input: SetXAnalyticsOptInInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = await AsyncConnectionsClient.set_x_analytics_opt_in(
            self._client,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get(
        self,
        key: str,
        *,
        stream: Optional[str] = SENTINEL,
        version: Optional[int] = SENTINEL,
        sig: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetConnectionsResponse]:
        data = await AsyncConnectionsClient.get(
            self._client,
            key,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "stream": stream,
                        "version": version,
                        "sig": sig,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def watch(
        self, key: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[AsyncStream[WatchConnectionsResponse]]:
        _call_client = self._client._for_one_call()
        data = AsyncConnectionsClient.watch(
            _call_client, key, request_options=request_options
        )
        return HttpResponse(
            data=data, response_source=lambda: _call_client._last_response
        )
