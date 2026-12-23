from typing import Any, Optional, cast as _typing_cast, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types.utils.base_model import build_request_model
from ..types.configure_slots_unprocessable_entity_response import (
    ConfigureSlotsUnprocessableEntityResponse_adapter,
)
from ..types import (
    CommandReceipt,
    ConfigureQueueSlotsRequest,
    ConfigureSlotsUnprocessableEntityResponse,
    ConsistencyMode,
    ConsistencyTimeoutEncoded,
    ForbiddenEncoded,
    GetSlotsQueuesResponse,
    NotSignedInEncoded,
)
from ..requests.configure_queue_slots_input_params import ConfigureQueueSlotsInputParams
from ..net.transport.serializer import Serializer
from ..net.transport.peal_response import PealResponse, PealMetadata
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import PealEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class QueuesClient(BaseService):
    """
    Fern-style resource client for QueuesClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._configure_slots_config: SdkConfig = {}
        self._get_slots_config: SdkConfig = {}

    def set_configure_slots_config(self, config: SdkConfig):
        """
        Sets method-level configuration for configure_slots.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._configure_slots_config = config
        return self

    def set_get_slots_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get_slots.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_slots_config = config
        return self

    @property
    def with_raw_response(self) -> "RawQueuesClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawQueuesClient(self)

    @cast_models
    def configure_slots(
        self,
        *,
        input: ConfigureQueueSlotsInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PealResponse[CommandReceipt]:
        """
        Replaces the workspace's weekly queue slots. Send the full list each time. `dayOfWeek` runs from 0 (Sunday) to 6 (Saturday).

        Parameters
        ----------
        input : ConfigureQueueSlotsInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PealResponse[CommandReceipt]
            Command accepted and committed to the event log.

        Examples
        --------
        from peal_social import Peal

        client = Peal(
            token="YOUR_TOKEN",
        )
        client.queues.configure_slots(
            input={
                "slots": [
                    {
                        "day_of_week": 0,
                        "time": {
                            "hour": 7,
                            "minute": 59
                        }
                    }
                ],
                "time_zone": "timeZone",
                "workspace_id": "workspaceId"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._configure_slots_config, request_options
        )

        request_body = build_request_model(
            ConfigureQueueSlotsRequest,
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
        Validator(ConfigureQueueSlotsRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/ConfigureQueueSlots",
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
        return PealResponse(
            data=(
                None
                if response in (b"", "")
                else (
                    CommandReceipt.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CommandReceipt, response)
                )
            ),
            raw=self._last_response.raw,
            metadata=PealMetadata(
                headers=self._last_response.headers, status_code=status
            ),
        )

    @cast_models
    def get_slots(
        self,
        key: str,
        *,
        stream: Optional[str] = SENTINEL,
        version: Optional[int] = SENTINEL,
        sig: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PealResponse[GetSlotsQueuesResponse]:
        """
        Reads the workspace's weekly publishing slots and the time zone they were saved in. Returns `null` when none were ever configured.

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
        PealResponse[GetSlotsQueuesResponse]
            Success

        Examples
        --------
        from peal_social import Peal

        client = Peal(
            token="YOUR_TOKEN",
        )
        client.queues.get_slots(
            key="key",
            stream="stream",
            version=0,
            sig="sig",
        )
        """

        Validator(str).validate(key, "key")
        Validator(str).is_optional().is_nullable().validate(stream, "stream")
        Validator(int).is_optional().is_nullable().validate(version, "version")
        Validator(str).is_optional().is_nullable().validate(sig, "sig")

        resolved_config = self._get_resolved_config(
            self._get_slots_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/WorkspaceQueueSlots/{{key}}",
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
        return PealResponse(
            data=(
                None
                if response in (b"", "")
                else (
                    GetSlotsQueuesResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(GetSlotsQueuesResponse, response)
                )
            ),
            raw=self._last_response.raw,
            metadata=PealMetadata(
                headers=self._last_response.headers, status_code=status
            ),
        )


class RawQueuesClient:
    """
    Raw-response client for QueuesClient.

    Each method delegates to the matching :class:`QueuesClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: QueuesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def configure_slots(
        self,
        *,
        input: ConfigureQueueSlotsInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PealResponse[CommandReceipt]]:
        data = QueuesClient.configure_slots(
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

    def get_slots(
        self,
        key: str,
        *,
        stream: Optional[str] = SENTINEL,
        version: Optional[int] = SENTINEL,
        sig: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PealResponse[GetSlotsQueuesResponse]]:
        data = QueuesClient.get_slots(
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


class AsyncQueuesClient(QueuesClient):
    """
    Async wrapper for QueuesClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawQueuesClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawQueuesClient(self)

    def configure_slots(  # type: ignore[override]
        self,
        *,
        input: ConfigureQueueSlotsInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CommandReceipt]:
        """
        Replaces the workspace's weekly queue slots. Send the full list each time. `dayOfWeek` runs from 0 (Sunday) to 6 (Saturday).

        Parameters
        ----------
        input : ConfigureQueueSlotsInput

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

        client = AsyncPeal(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.queues.configure_slots(
                input={
                    "slots": [
                        {
                            "day_of_week": 0,
                            "time": {
                                "hour": 7,
                                "minute": 59
                            }
                        }
                    ],
                    "time_zone": "timeZone",
                    "workspace_id": "workspaceId"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().configure_slots)(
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

    def get_slots(  # type: ignore[override]
        self,
        key: str,
        *,
        stream: Optional[str] = SENTINEL,
        version: Optional[int] = SENTINEL,
        sig: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[GetSlotsQueuesResponse]:
        """
        Reads the workspace's weekly publishing slots and the time zone they were saved in. Returns `null` when none were ever configured.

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
        GetSlotsQueuesResponse
            Success

        Examples
        --------
        import asyncio

        from peal_social import AsyncPeal

        client = AsyncPeal(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.queues.get_slots(
                key="key",
                stream="stream",
                version=0,
                sig="sig",
            )


        asyncio.run(main())
        """
        return to_async(super().get_slots)(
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


class AsyncRawQueuesClient:
    """
    Async raw-response client for AsyncQueuesClient.
    """

    def __init__(self, client: AsyncQueuesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def configure_slots(
        self,
        *,
        input: ConfigureQueueSlotsInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PealResponse[CommandReceipt]]:
        data = await AsyncQueuesClient.configure_slots(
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

    async def get_slots(
        self,
        key: str,
        *,
        stream: Optional[str] = SENTINEL,
        version: Optional[int] = SENTINEL,
        sig: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PealResponse[GetSlotsQueuesResponse]]:
        data = await AsyncQueuesClient.get_slots(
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
