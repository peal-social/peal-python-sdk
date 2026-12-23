from typing import Any, Optional, cast as _typing_cast
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types import CapabilitiesEnvelope
from ..net.transport.serializer import Serializer
from ..net.transport.peal_response import PealResponse, PealMetadata
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import PealEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class CapabilitiesClient(BaseService):
    """
    Fern-style resource client for CapabilitiesClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._get_config: SdkConfig = {}

    def set_get_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_config = config
        return self

    @property
    def with_raw_response(self) -> "RawCapabilitiesClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawCapabilitiesClient(self)

    @cast_models
    def get(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> PealResponse[CapabilitiesEnvelope]:
        """
        Lists the social and ad networks this Peal server has switched on, with the API version it uses for each.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PealResponse[CapabilitiesEnvelope]
            Envelope wrapping live platform capabilities.

        Examples
        --------
        from peal_social import Peal

        client = Peal(
            token="YOUR_TOKEN",
        )
        client.capabilities.get()
        """

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/capabilities",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return PealResponse(
            data=(
                None
                if response in (b"", "")
                else (
                    CapabilitiesEnvelope.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CapabilitiesEnvelope, response)
                )
            ),
            raw=self._last_response.raw,
            metadata=PealMetadata(
                headers=self._last_response.headers, status_code=status
            ),
        )


class RawCapabilitiesClient:
    """
    Raw-response client for CapabilitiesClient.

    Each method delegates to the matching :class:`CapabilitiesClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: CapabilitiesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def get(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PealResponse[CapabilitiesEnvelope]]:
        data = CapabilitiesClient.get(self._client, request_options=request_options)
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncCapabilitiesClient(CapabilitiesClient):
    """
    Async wrapper for CapabilitiesClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawCapabilitiesClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawCapabilitiesClient(self)

    def get(  # type: ignore[override]
        self, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[CapabilitiesEnvelope]:
        """
        Lists the social and ad networks this Peal server has switched on, with the API version it uses for each.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CapabilitiesEnvelope
            Envelope wrapping live platform capabilities.

        Examples
        --------
        import asyncio

        from peal_social import AsyncPeal

        client = AsyncPeal(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.capabilities.get()


        asyncio.run(main())
        """
        return to_async(super().get)(request_options=request_options)


class AsyncRawCapabilitiesClient:
    """
    Async raw-response client for AsyncCapabilitiesClient.
    """

    def __init__(self, client: AsyncCapabilitiesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def get(
        self, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[PealResponse[CapabilitiesEnvelope]]:
        data = await AsyncCapabilitiesClient.get(
            self._client, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)
