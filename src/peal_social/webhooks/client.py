from typing import Any, Optional, cast as _typing_cast, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types.utils.base_model import build_request_model
from ..types.revoke_unprocessable_entity_response import (
    RevokeUnprocessableEntityResponse_adapter,
)
from ..types.revoke_forbidden_response import RevokeForbiddenResponse_adapter
from ..types.register_unprocessable_entity_response import (
    RegisterUnprocessableEntityResponse_adapter,
)
from ..types.register_forbidden_response import RegisterForbiddenResponse_adapter
from ..types import (
    ApiBadRequestErrorEncoded,
    ApiConflictErrorEncoded,
    ApiForbiddenErrorEncoded,
    ApiNotFoundErrorEncoded,
    ApiServiceUnavailableErrorEncoded,
    ApiUnauthorizedErrorEncoded,
    CommandReceipt,
    ConsistencyMode,
    ConsistencyTimeoutEncoded,
    ForbiddenEncoded,
    ListWebhooksResponse,
    NotSignedInEncoded,
    RegisterForbiddenResponse,
    RegisterUnprocessableEntityResponse,
    RegisterWebhookEndpointRequest,
    RegisterWebhookEndpointResponse,
    ReplayDeliveryWebhooksResponse,
    RevokeForbiddenResponse,
    RevokeUnprocessableEntityResponse,
    RevokeWebhookEndpointRequest,
    SendTestWebhookRequest,
    SendTestWebhooksResponse,
)
from ..requests.revoke_webhook_endpoint_input_params import (
    RevokeWebhookEndpointInputParams,
)
from ..requests.register_webhook_endpoint_input_params import (
    RegisterWebhookEndpointInputParams,
)
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import PealEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class WebhooksClient(BaseService):
    """
    Fern-style resource client for WebhooksClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._register_config: SdkConfig = {}
        self._revoke_config: SdkConfig = {}
        self._replay_delivery_config: SdkConfig = {}
        self._send_test_config: SdkConfig = {}
        self._list_config: SdkConfig = {}

    def set_register_config(self, config: SdkConfig):
        """
        Sets method-level configuration for register.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._register_config = config
        return self

    def set_revoke_config(self, config: SdkConfig):
        """
        Sets method-level configuration for revoke.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._revoke_config = config
        return self

    def set_replay_delivery_config(self, config: SdkConfig):
        """
        Sets method-level configuration for replay_delivery.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._replay_delivery_config = config
        return self

    def set_send_test_config(self, config: SdkConfig):
        """
        Sets method-level configuration for send_test.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._send_test_config = config
        return self

    def set_list_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_config = config
        return self

    @property
    def with_raw_response(self) -> "RawWebhooksClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawWebhooksClient(self)

    @cast_models
    def register(
        self,
        *,
        input: RegisterWebhookEndpointInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> RegisterWebhookEndpointResponse:
        """
        Adds an HTTPS address that Peal calls when the events you choose happen.

        Parameters
        ----------
        input : RegisterWebhookEndpointInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegisterWebhookEndpointResponse
            Command accepted and committed to the event log.

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.webhooks.register(
            command_id="cmd_register_hook_01",
            input={
                "endpoint_id": "wh_northstar_ops",
                "events": [
                    "post.published",
                    "post.failed",
                    "social_account.reconnect_required",
                    "ad_change.proposed",
                    "ad_change.updated"
                ],
                "secret": "whsec_northstar_demo_signing_key",
                "url": "https://hooks.northstar.example/peal",
                "workspace_id": "ws_northstar"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._register_config, request_options
        )

        request_body = build_request_model(
            RegisterWebhookEndpointRequest,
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
        Validator(RegisterWebhookEndpointRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/RegisterWebhookEndpoint",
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
            RegisterWebhookEndpointResponse,
            (
                None
                if response in (b"", "")
                else (
                    RegisterWebhookEndpointResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(RegisterWebhookEndpointResponse, response)
                )
            ),
        )

    @cast_models
    def revoke(
        self,
        *,
        input: RevokeWebhookEndpointInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CommandReceipt:
        """
        Stops sending events to an address.

        Parameters
        ----------
        input : RevokeWebhookEndpointInput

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
        client.webhooks.revoke(
            input={
                "endpoint_id": "endpointId",
                "workspace_id": "workspaceId"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._revoke_config, request_options
        )

        request_body = build_request_model(
            RevokeWebhookEndpointRequest,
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
        Validator(RevokeWebhookEndpointRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/RevokeWebhookEndpoint",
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
    def replay_delivery(
        self,
        endpoint_id: str,
        delivery_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> ReplayDeliveryWebhooksResponse:
        """
        Sends a failed webhook delivery again.

        Parameters
        ----------
        endpoint_id : str

        delivery_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReplayDeliveryWebhooksResponse
            Success

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.webhooks.replay_delivery(
            delivery_id="deliveryId",
            endpoint_id="endpointId",
        )
        """

        Validator(str).validate(delivery_id, "delivery_id")
        Validator(str).validate(endpoint_id, "endpoint_id")

        resolved_config = self._get_resolved_config(
            self._replay_delivery_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/webhooks/endpoints/{{endpointId}}/deliveries/{{deliveryId}}/replay",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .add_path("deliveryId", delivery_id)
            .add_path("endpointId", endpoint_id)
            .add_error(400, ApiBadRequestErrorEncoded)
            .add_error(404, ApiNotFoundErrorEncoded)
            .add_error(409, ApiConflictErrorEncoded)
            .add_error(503, ApiServiceUnavailableErrorEncoded)
            .serialize()
            .set_method("POST")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ReplayDeliveryWebhooksResponse,
            (
                None
                if response in (b"", "")
                else (
                    ReplayDeliveryWebhooksResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ReplayDeliveryWebhooksResponse, response)
                )
            ),
        )

    @cast_models
    def send_test(
        self,
        endpoint_id: str,
        *,
        event_type: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> SendTestWebhooksResponse:
        """
        Sends a signed test event to a webhook.

        Parameters
        ----------
        endpoint_id : str

        event_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SendTestWebhooksResponse
            Success

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.webhooks.send_test(
            endpoint_id="endpointId",
        )
        """

        Validator(str).validate(endpoint_id, "endpoint_id")

        resolved_config = self._get_resolved_config(
            self._send_test_config, request_options
        )

        request_body = build_request_model(
            SendTestWebhookRequest,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"event_type": event_type}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(SendTestWebhookRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/webhooks/endpoints/{{endpointId}}/test",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .add_path("endpointId", endpoint_id)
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
            SendTestWebhooksResponse,
            (
                None
                if response in (b"", "")
                else (
                    SendTestWebhooksResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(SendTestWebhooksResponse, response)
                )
            ),
        )

    @cast_models
    def list(
        self,
        key: str,
        *,
        stream: Optional[str] = SENTINEL,
        version: Optional[int] = SENTINEL,
        sig: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ListWebhooksResponse:
        """
        Lists active webhook endpoints with their URL, events and creation time. Signing secrets are never returned. Requires an owner; API keys need the `workspace:write` scope.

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
        ListWebhooksResponse
            Success

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.webhooks.list(
            key="key",
            stream="stream",
            version=7,
            sig="sig",
        )
        """

        Validator(str).validate(key, "key")
        Validator(str).is_optional().is_nullable().validate(stream, "stream")
        Validator(int).is_optional().is_nullable().validate(version, "version")
        Validator(str).is_optional().is_nullable().validate(sig, "sig")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/WorkspaceWebhooks/{{key}}",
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
            ListWebhooksResponse,
            (
                None
                if response in (b"", "")
                else (
                    ListWebhooksResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ListWebhooksResponse, response)
                )
            ),
        )


class RawWebhooksClient:
    """
    Raw-response client for WebhooksClient.

    Each method delegates to the matching :class:`WebhooksClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: WebhooksClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def register(
        self,
        *,
        input: RegisterWebhookEndpointInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RegisterWebhookEndpointResponse]:
        data = WebhooksClient.register(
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

    def revoke(
        self,
        *,
        input: RevokeWebhookEndpointInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = WebhooksClient.revoke(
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

    def replay_delivery(
        self,
        endpoint_id: str,
        delivery_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReplayDeliveryWebhooksResponse]:
        data = WebhooksClient.replay_delivery(
            self._client, endpoint_id, delivery_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def send_test(
        self,
        endpoint_id: str,
        *,
        event_type: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[SendTestWebhooksResponse]:
        data = WebhooksClient.send_test(
            self._client,
            endpoint_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"event_type": event_type}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def list(
        self,
        key: str,
        *,
        stream: Optional[str] = SENTINEL,
        version: Optional[int] = SENTINEL,
        sig: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ListWebhooksResponse]:
        data = WebhooksClient.list(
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


class AsyncWebhooksClient(WebhooksClient):
    """
    Async wrapper for WebhooksClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawWebhooksClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawWebhooksClient(self)

    def register(  # type: ignore[override]
        self,
        *,
        input: RegisterWebhookEndpointInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[RegisterWebhookEndpointResponse]:
        """
        Adds an HTTPS address that Peal calls when the events you choose happen.

        Parameters
        ----------
        input : RegisterWebhookEndpointInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegisterWebhookEndpointResponse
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
            await client.webhooks.register(
                command_id="cmd_register_hook_01",
                input={
                    "endpoint_id": "wh_northstar_ops",
                    "events": [
                        "post.published",
                        "post.failed",
                        "social_account.reconnect_required",
                        "ad_change.proposed",
                        "ad_change.updated"
                    ],
                    "secret": "whsec_northstar_demo_signing_key",
                    "url": "https://hooks.northstar.example/peal",
                    "workspace_id": "ws_northstar"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().register)(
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

    def revoke(  # type: ignore[override]
        self,
        *,
        input: RevokeWebhookEndpointInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CommandReceipt]:
        """
        Stops sending events to an address.

        Parameters
        ----------
        input : RevokeWebhookEndpointInput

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
            await client.webhooks.revoke(
                input={
                    "endpoint_id": "endpointId",
                    "workspace_id": "workspaceId"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().revoke)(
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

    def replay_delivery(  # type: ignore[override]
        self,
        endpoint_id: str,
        delivery_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReplayDeliveryWebhooksResponse]:
        """
        Sends a failed webhook delivery again.

        Parameters
        ----------
        endpoint_id : str

        delivery_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReplayDeliveryWebhooksResponse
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
            await client.webhooks.replay_delivery(
                delivery_id="deliveryId",
                endpoint_id="endpointId",
            )


        asyncio.run(main())
        """
        return to_async(super().replay_delivery)(
            endpoint_id, delivery_id, request_options=request_options
        )

    def send_test(  # type: ignore[override]
        self,
        endpoint_id: str,
        *,
        event_type: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[SendTestWebhooksResponse]:
        """
        Sends a signed test event to a webhook.

        Parameters
        ----------
        endpoint_id : str

        event_type : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SendTestWebhooksResponse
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
            await client.webhooks.send_test(
                endpoint_id="endpointId",
            )


        asyncio.run(main())
        """
        return to_async(super().send_test)(
            endpoint_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"event_type": event_type}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def list(  # type: ignore[override]
        self,
        key: str,
        *,
        stream: Optional[str] = SENTINEL,
        version: Optional[int] = SENTINEL,
        sig: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ListWebhooksResponse]:
        """
        Lists active webhook endpoints with their URL, events and creation time. Signing secrets are never returned. Requires an owner; API keys need the `workspace:write` scope.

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
        ListWebhooksResponse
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
            await client.webhooks.list(
                key="key",
                stream="stream",
                version=7,
                sig="sig",
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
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


class AsyncRawWebhooksClient:
    """
    Async raw-response client for AsyncWebhooksClient.
    """

    def __init__(self, client: AsyncWebhooksClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def register(
        self,
        *,
        input: RegisterWebhookEndpointInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RegisterWebhookEndpointResponse]:
        data = await AsyncWebhooksClient.register(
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

    async def revoke(
        self,
        *,
        input: RevokeWebhookEndpointInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = await AsyncWebhooksClient.revoke(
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

    async def replay_delivery(
        self,
        endpoint_id: str,
        delivery_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReplayDeliveryWebhooksResponse]:
        data = await AsyncWebhooksClient.replay_delivery(
            self._client, endpoint_id, delivery_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def send_test(
        self,
        endpoint_id: str,
        *,
        event_type: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[SendTestWebhooksResponse]:
        data = await AsyncWebhooksClient.send_test(
            self._client,
            endpoint_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"event_type": event_type}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def list(
        self,
        key: str,
        *,
        stream: Optional[str] = SENTINEL,
        version: Optional[int] = SENTINEL,
        sig: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ListWebhooksResponse]:
        data = await AsyncWebhooksClient.list(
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
