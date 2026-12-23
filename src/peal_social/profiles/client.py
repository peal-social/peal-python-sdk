from typing import Any, Optional, cast as _typing_cast, Dict, Union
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
    CreateProfileRequest,
    CreateProfilesResponse,
    GetProfilesResponse,
    ListProfilesResponse,
    UpsertByExternalIdProfilesResponse,
    UpsertProfileBody,
)
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import PealEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class ProfilesClient(BaseService):
    """
    Fern-style resource client for ProfilesClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._list_config: SdkConfig = {}
        self._create_config: SdkConfig = {}
        self._get_config: SdkConfig = {}
        self._upsert_by_external_id_config: SdkConfig = {}

    def set_list_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_config = config
        return self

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

    def set_upsert_by_external_id_config(self, config: SdkConfig):
        """
        Sets method-level configuration for upsert_by_external_id.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._upsert_by_external_id_config = config
        return self

    @property
    def with_raw_response(self) -> "RawProfilesClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawProfilesClient(self)

    @cast_models
    def list(
        self,
        *,
        cursor: Optional[str] = SENTINEL,
        external_id: Optional[str] = SENTINEL,
        limit: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ListProfilesResponse:
        """
        Lists the customer profiles in your workspace. Filter by `externalId` to find one by your own ID.

        Parameters
        ----------
        cursor : typing.Optional[str]

        external_id : typing.Optional[str]

        limit : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListProfilesResponse
            Success

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.profiles.list(
            cursor="cursor",
            external_id="externalId",
            limit="limit",
        )
        """

        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")
        Validator(str).is_optional().is_nullable().validate(external_id, "external_id")
        Validator(str).is_optional().is_nullable().validate(limit, "limit")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/profiles",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .add_query("cursor", cursor)
            .add_query("externalId", external_id)
            .add_query("limit", limit)
            .add_error(400, ApiBadRequestErrorEncoded)
            .add_error(404, ApiNotFoundErrorEncoded)
            .add_error(409, ApiConflictErrorEncoded)
            .add_error(503, ApiServiceUnavailableErrorEncoded)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ListProfilesResponse,
            (
                None
                if response in (b"", "")
                else (
                    ListProfilesResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ListProfilesResponse, response)
                )
            ),
        )

    @cast_models
    def create(
        self,
        *,
        display_name: str,
        external_id: str,
        metadata: Optional[dict] = SENTINEL,
        time_zone: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CreateProfilesResponse:
        """
        Creates a profile that groups one customer's accounts. To create or update in one call, use the upsert endpoint.

        Parameters
        ----------
        display_name : str

        external_id : str

        metadata : typing.Optional[typing.Dict[str, str]]

        time_zone : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateProfilesResponse
            Success

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.profiles.create(
            display_name="displayName",
            external_id="externalId",
        )
        """

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = build_request_model(
            CreateProfileRequest,
            display_name=display_name,
            external_id=external_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"metadata": metadata, "time_zone": time_zone}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(CreateProfileRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/profiles",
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
            CreateProfilesResponse,
            (
                None
                if response in (b"", "")
                else (
                    CreateProfilesResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CreateProfilesResponse, response)
                )
            ),
        )

    @cast_models
    def get(
        self, profile_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> GetProfilesResponse:
        """
        Returns one customer profile.

        Parameters
        ----------
        profile_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetProfilesResponse
            Success

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.profiles.get(
            profile_id="profileId",
        )
        """

        Validator(str).validate(profile_id, "profile_id")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/profiles/{{profileId}}",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .add_path("profileId", profile_id)
            .add_error(400, ApiBadRequestErrorEncoded)
            .add_error(404, ApiNotFoundErrorEncoded)
            .add_error(409, ApiConflictErrorEncoded)
            .add_error(503, ApiServiceUnavailableErrorEncoded)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            GetProfilesResponse,
            (
                None
                if response in (b"", "")
                else (
                    GetProfilesResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(GetProfilesResponse, response)
                )
            ),
        )

    @cast_models
    def upsert_by_external_id(
        self,
        external_id: str,
        *,
        display_name: str,
        metadata: Optional[dict] = SENTINEL,
        time_zone: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> UpsertByExternalIdProfilesResponse:
        """
        Creates a profile for your own customer ID, or updates it if it already exists. You can call it as often as you like.

        Parameters
        ----------
        external_id : str

        display_name : str

        metadata : typing.Optional[typing.Dict[str, str]]

        time_zone : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpsertByExternalIdProfilesResponse
            Success

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.profiles.upsert_by_external_id(
            external_id="externalId",
            display_name="displayName",
        )
        """

        Validator(str).validate(external_id, "external_id")

        resolved_config = self._get_resolved_config(
            self._upsert_by_external_id_config, request_options
        )

        request_body = build_request_model(
            UpsertProfileBody,
            display_name=display_name,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"metadata": metadata, "time_zone": time_zone}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(UpsertProfileBody).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/profiles/by-external/{{externalId}}",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .add_path("externalId", external_id)
            .add_error(400, ApiBadRequestErrorEncoded)
            .add_error(404, ApiNotFoundErrorEncoded)
            .add_error(409, ApiConflictErrorEncoded)
            .add_error(503, ApiServiceUnavailableErrorEncoded)
            .serialize()
            .set_method("PUT")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            UpsertByExternalIdProfilesResponse,
            (
                None
                if response in (b"", "")
                else (
                    UpsertByExternalIdProfilesResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(UpsertByExternalIdProfilesResponse, response)
                )
            ),
        )


class RawProfilesClient:
    """
    Raw-response client for ProfilesClient.

    Each method delegates to the matching :class:`ProfilesClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: ProfilesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list(
        self,
        *,
        cursor: Optional[str] = SENTINEL,
        external_id: Optional[str] = SENTINEL,
        limit: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ListProfilesResponse]:
        data = ProfilesClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "cursor": cursor,
                        "external_id": external_id,
                        "limit": limit,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def create(
        self,
        *,
        display_name: str,
        external_id: str,
        metadata: Optional[dict] = SENTINEL,
        time_zone: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateProfilesResponse]:
        data = ProfilesClient.create(
            self._client,
            display_name=display_name,
            external_id=external_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"metadata": metadata, "time_zone": time_zone}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get(
        self, profile_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[GetProfilesResponse]:
        data = ProfilesClient.get(
            self._client, profile_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def upsert_by_external_id(
        self,
        external_id: str,
        *,
        display_name: str,
        metadata: Optional[dict] = SENTINEL,
        time_zone: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[UpsertByExternalIdProfilesResponse]:
        data = ProfilesClient.upsert_by_external_id(
            self._client,
            external_id,
            display_name=display_name,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"metadata": metadata, "time_zone": time_zone}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncProfilesClient(ProfilesClient):
    """
    Async wrapper for ProfilesClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawProfilesClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawProfilesClient(self)

    def list(  # type: ignore[override]
        self,
        *,
        cursor: Optional[str] = SENTINEL,
        external_id: Optional[str] = SENTINEL,
        limit: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ListProfilesResponse]:
        """
        Lists the customer profiles in your workspace. Filter by `externalId` to find one by your own ID.

        Parameters
        ----------
        cursor : typing.Optional[str]

        external_id : typing.Optional[str]

        limit : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListProfilesResponse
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
            await client.profiles.list(
                cursor="cursor",
                external_id="externalId",
                limit="limit",
            )


        asyncio.run(main())
        """
        return to_async(super().list)(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "cursor": cursor,
                        "external_id": external_id,
                        "limit": limit,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def create(  # type: ignore[override]
        self,
        *,
        display_name: str,
        external_id: str,
        metadata: Optional[dict] = SENTINEL,
        time_zone: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CreateProfilesResponse]:
        """
        Creates a profile that groups one customer's accounts. To create or update in one call, use the upsert endpoint.

        Parameters
        ----------
        display_name : str

        external_id : str

        metadata : typing.Optional[typing.Dict[str, str]]

        time_zone : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateProfilesResponse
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
            await client.profiles.create(
                display_name="displayName",
                external_id="externalId",
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            display_name=display_name,
            external_id=external_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"metadata": metadata, "time_zone": time_zone}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get(  # type: ignore[override]
        self, profile_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[GetProfilesResponse]:
        """
        Returns one customer profile.

        Parameters
        ----------
        profile_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetProfilesResponse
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
            await client.profiles.get(
                profile_id="profileId",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(profile_id, request_options=request_options)

    def upsert_by_external_id(  # type: ignore[override]
        self,
        external_id: str,
        *,
        display_name: str,
        metadata: Optional[dict] = SENTINEL,
        time_zone: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[UpsertByExternalIdProfilesResponse]:
        """
        Creates a profile for your own customer ID, or updates it if it already exists. You can call it as often as you like.

        Parameters
        ----------
        external_id : str

        display_name : str

        metadata : typing.Optional[typing.Dict[str, str]]

        time_zone : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpsertByExternalIdProfilesResponse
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
            await client.profiles.upsert_by_external_id(
                external_id="externalId",
                display_name="displayName",
            )


        asyncio.run(main())
        """
        return to_async(super().upsert_by_external_id)(
            external_id,
            display_name=display_name,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"metadata": metadata, "time_zone": time_zone}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )


class AsyncRawProfilesClient:
    """
    Async raw-response client for AsyncProfilesClient.
    """

    def __init__(self, client: AsyncProfilesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list(
        self,
        *,
        cursor: Optional[str] = SENTINEL,
        external_id: Optional[str] = SENTINEL,
        limit: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ListProfilesResponse]:
        data = await AsyncProfilesClient.list(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "cursor": cursor,
                        "external_id": external_id,
                        "limit": limit,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def create(
        self,
        *,
        display_name: str,
        external_id: str,
        metadata: Optional[dict] = SENTINEL,
        time_zone: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateProfilesResponse]:
        data = await AsyncProfilesClient.create(
            self._client,
            display_name=display_name,
            external_id=external_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"metadata": metadata, "time_zone": time_zone}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get(
        self, profile_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[GetProfilesResponse]:
        data = await AsyncProfilesClient.get(
            self._client, profile_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def upsert_by_external_id(
        self,
        external_id: str,
        *,
        display_name: str,
        metadata: Optional[dict] = SENTINEL,
        time_zone: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[UpsertByExternalIdProfilesResponse]:
        data = await AsyncProfilesClient.upsert_by_external_id(
            self._client,
            external_id,
            display_name=display_name,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"metadata": metadata, "time_zone": time_zone}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
