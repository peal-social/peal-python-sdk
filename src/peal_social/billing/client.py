from typing import Any, Optional, cast as _typing_cast, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types.utils.base_model import build_request_model
from ..types.remove_payment_method_unprocessable_entity_response import (
    RemovePaymentMethodUnprocessableEntityResponse_adapter,
)
from ..types.remove_payment_method_forbidden_response import (
    RemovePaymentMethodForbiddenResponse_adapter,
)
from ..types.configure_x_guardrail_unprocessable_entity_response import (
    ConfigureXGuardrailUnprocessableEntityResponse_adapter,
)
from ..types.configure_x_guardrail_forbidden_response import (
    ConfigureXGuardrailForbiddenResponse_adapter,
)
from ..types.cancel_subscription_unprocessable_entity_response import (
    CancelSubscriptionUnprocessableEntityResponse_adapter,
)
from ..types.cancel_subscription_forbidden_response import (
    CancelSubscriptionForbiddenResponse_adapter,
)
from ..types import (
    ApiBadRequestErrorEncoded,
    ApiConflictErrorEncoded,
    ApiForbiddenErrorEncoded,
    ApiNotFoundErrorEncoded,
    ApiServiceUnavailableErrorEncoded,
    ApiUnauthorizedErrorEncoded,
    CancelSubscriptionForbiddenResponse,
    CancelSubscriptionRequest,
    CancelSubscriptionUnprocessableEntityResponse,
    CommandReceipt,
    ConfigureXGuardrailForbiddenResponse,
    ConfigureXGuardrailRequest,
    ConfigureXGuardrailUnprocessableEntityResponse,
    ConsistencyMode,
    ConsistencyTimeoutEncoded,
    ForbiddenEncoded,
    GetEntitlementsBillingResponse,
    GetUsageBillingResponse,
    NotSignedInEncoded,
    RemovePaymentMethodForbiddenResponse,
    RemovePaymentMethodRequest,
    RemovePaymentMethodUnprocessableEntityResponse,
)
from ..requests.remove_payment_method_input_params import RemovePaymentMethodInputParams
from ..requests.configure_x_guardrail_input_params import ConfigureXGuardrailInputParams
from ..requests.cancel_subscription_input_params import CancelSubscriptionInputParams
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import PealEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class BillingClient(BaseService):
    """
    Fern-style resource client for BillingClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._cancel_subscription_config: SdkConfig = {}
        self._configure_x_guardrail_config: SdkConfig = {}
        self._remove_payment_method_config: SdkConfig = {}
        self._get_usage_config: SdkConfig = {}
        self._get_entitlements_config: SdkConfig = {}

    def set_cancel_subscription_config(self, config: SdkConfig):
        """
        Sets method-level configuration for cancel_subscription.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._cancel_subscription_config = config
        return self

    def set_configure_x_guardrail_config(self, config: SdkConfig):
        """
        Sets method-level configuration for configure_x_guardrail.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._configure_x_guardrail_config = config
        return self

    def set_remove_payment_method_config(self, config: SdkConfig):
        """
        Sets method-level configuration for remove_payment_method.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._remove_payment_method_config = config
        return self

    def set_get_usage_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get_usage.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_usage_config = config
        return self

    def set_get_entitlements_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get_entitlements.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_entitlements_config = config
        return self

    @property
    def with_raw_response(self) -> "RawBillingClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawBillingClient(self)

    @cast_models
    def cancel_subscription(
        self,
        *,
        input: CancelSubscriptionInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CommandReceipt:
        """
        Cancels the workspace's plan. Set `cancelImmediately` to `false` to keep it until the end of the paid period.

        Parameters
        ----------
        input : CancelSubscriptionInput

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
        client.billing.cancel_subscription(
            input={
                "cancel_immediately": False,
                "workspace_id": "workspaceId"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._cancel_subscription_config, request_options
        )

        request_body = build_request_model(
            CancelSubscriptionRequest,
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
        Validator(CancelSubscriptionRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/CancelSubscription",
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
    def configure_x_guardrail(
        self,
        *,
        input: ConfigureXGuardrailInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CommandReceipt:
        """
        Chooses what happens after the plan's X posts are used up, and sets the monthly cap for extra ones.

        Parameters
        ----------
        input : ConfigureXGuardrailInput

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
        client.billing.configure_x_guardrail(
            input={
                "mode": "includedAllowance",
                "monthly_cap_cents": 3561034595740197,
                "workspace_id": "workspaceId"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._configure_x_guardrail_config, request_options
        )

        request_body = build_request_model(
            ConfigureXGuardrailRequest,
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
        Validator(ConfigureXGuardrailRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/ConfigureXGuardrail",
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
    def remove_payment_method(
        self,
        *,
        input: RemovePaymentMethodInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CommandReceipt:
        """
        Deletes the workspace's saved card. Cancel an active subscription first.

        Parameters
        ----------
        input : RemovePaymentMethodInput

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
        client.billing.remove_payment_method(
            input={
                "workspace_id": "workspaceId"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._remove_payment_method_config, request_options
        )

        request_body = build_request_model(
            RemovePaymentMethodRequest,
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
        Validator(RemovePaymentMethodRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/RemovePaymentMethod",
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
    def get_usage(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> GetUsageBillingResponse:
        """
        Returns the plan, connected accounts, posts published this month, and failed webhook deliveries.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetUsageBillingResponse
            Success

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.billing.get_usage()
        """

        resolved_config = self._get_resolved_config(
            self._get_usage_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/usage",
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
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            GetUsageBillingResponse,
            (
                None
                if response in (b"", "")
                else (
                    GetUsageBillingResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(GetUsageBillingResponse, response)
                )
            ),
        )

    @cast_models
    def get_entitlements(
        self,
        key: str,
        *,
        stream: Optional[str] = SENTINEL,
        version: Optional[int] = SENTINEL,
        sig: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> GetEntitlementsBillingResponse:
        """
        Returns the workspace's plan, its limits, and X usage this month.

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
        GetEntitlementsBillingResponse
            Success

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.billing.get_entitlements(
            key="key",
            stream="stream",
            version=9,
            sig="sig",
        )
        """

        Validator(str).validate(key, "key")
        Validator(str).is_optional().is_nullable().validate(stream, "stream")
        Validator(int).is_optional().is_nullable().validate(version, "version")
        Validator(str).is_optional().is_nullable().validate(sig, "sig")

        resolved_config = self._get_resolved_config(
            self._get_entitlements_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/WorkspaceEntitlements/{{key}}",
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
            GetEntitlementsBillingResponse,
            (
                None
                if response in (b"", "")
                else (
                    GetEntitlementsBillingResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(GetEntitlementsBillingResponse, response)
                )
            ),
        )


class RawBillingClient:
    """
    Raw-response client for BillingClient.

    Each method delegates to the matching :class:`BillingClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: BillingClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def cancel_subscription(
        self,
        *,
        input: CancelSubscriptionInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = BillingClient.cancel_subscription(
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

    def configure_x_guardrail(
        self,
        *,
        input: ConfigureXGuardrailInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = BillingClient.configure_x_guardrail(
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

    def remove_payment_method(
        self,
        *,
        input: RemovePaymentMethodInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = BillingClient.remove_payment_method(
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

    def get_usage(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[GetUsageBillingResponse]:
        data = BillingClient.get_usage(self._client, request_options=request_options)
        return HttpResponse(data=data, response=self._client._last_response)

    def get_entitlements(
        self,
        key: str,
        *,
        stream: Optional[str] = SENTINEL,
        version: Optional[int] = SENTINEL,
        sig: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetEntitlementsBillingResponse]:
        data = BillingClient.get_entitlements(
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


class AsyncBillingClient(BillingClient):
    """
    Async wrapper for BillingClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawBillingClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawBillingClient(self)

    def cancel_subscription(  # type: ignore[override]
        self,
        *,
        input: CancelSubscriptionInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CommandReceipt]:
        """
        Cancels the workspace's plan. Set `cancelImmediately` to `false` to keep it until the end of the paid period.

        Parameters
        ----------
        input : CancelSubscriptionInput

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
            await client.billing.cancel_subscription(
                input={
                    "cancel_immediately": False,
                    "workspace_id": "workspaceId"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().cancel_subscription)(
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

    def configure_x_guardrail(  # type: ignore[override]
        self,
        *,
        input: ConfigureXGuardrailInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CommandReceipt]:
        """
        Chooses what happens after the plan's X posts are used up, and sets the monthly cap for extra ones.

        Parameters
        ----------
        input : ConfigureXGuardrailInput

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
            await client.billing.configure_x_guardrail(
                input={
                    "mode": "includedAllowance",
                    "monthly_cap_cents": 3561034595740197,
                    "workspace_id": "workspaceId"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().configure_x_guardrail)(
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

    def remove_payment_method(  # type: ignore[override]
        self,
        *,
        input: RemovePaymentMethodInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CommandReceipt]:
        """
        Deletes the workspace's saved card. Cancel an active subscription first.

        Parameters
        ----------
        input : RemovePaymentMethodInput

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
            await client.billing.remove_payment_method(
                input={
                    "workspace_id": "workspaceId"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().remove_payment_method)(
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

    def get_usage(  # type: ignore[override]
        self, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[GetUsageBillingResponse]:
        """
        Returns the plan, connected accounts, posts published this month, and failed webhook deliveries.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetUsageBillingResponse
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
            await client.billing.get_usage()


        asyncio.run(main())
        """
        return to_async(super().get_usage)(request_options=request_options)

    def get_entitlements(  # type: ignore[override]
        self,
        key: str,
        *,
        stream: Optional[str] = SENTINEL,
        version: Optional[int] = SENTINEL,
        sig: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[GetEntitlementsBillingResponse]:
        """
        Returns the workspace's plan, its limits, and X usage this month.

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
        GetEntitlementsBillingResponse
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
            await client.billing.get_entitlements(
                key="key",
                stream="stream",
                version=9,
                sig="sig",
            )


        asyncio.run(main())
        """
        return to_async(super().get_entitlements)(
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


class AsyncRawBillingClient:
    """
    Async raw-response client for AsyncBillingClient.
    """

    def __init__(self, client: AsyncBillingClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def cancel_subscription(
        self,
        *,
        input: CancelSubscriptionInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = await AsyncBillingClient.cancel_subscription(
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

    async def configure_x_guardrail(
        self,
        *,
        input: ConfigureXGuardrailInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = await AsyncBillingClient.configure_x_guardrail(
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

    async def remove_payment_method(
        self,
        *,
        input: RemovePaymentMethodInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = await AsyncBillingClient.remove_payment_method(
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

    async def get_usage(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[GetUsageBillingResponse]:
        data = await AsyncBillingClient.get_usage(
            self._client, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get_entitlements(
        self,
        key: str,
        *,
        stream: Optional[str] = SENTINEL,
        version: Optional[int] = SENTINEL,
        sig: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetEntitlementsBillingResponse]:
        data = await AsyncBillingClient.get_entitlements(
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
