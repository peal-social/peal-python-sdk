from typing import Any, Optional, cast as _typing_cast, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types import (
    AnalyticsBackfillPendingResponse,
    ApiBadRequestErrorEncoded,
    ApiConflictErrorEncoded,
    ApiForbiddenErrorEncoded,
    ApiNotFoundErrorEncoded,
    ApiServiceUnavailableErrorEncoded,
    ApiUnauthorizedErrorEncoded,
    ConsistencyTimeoutEncoded,
    ForbiddenEncoded,
    GetAnalyticsResponse,
    GetDeltaAnalyticsResponse,
    NotSignedInEncoded,
    OrganicAccountsAnalyticsResponse,
    OrganicPostsAnalyticsReadyResponse,
    PaidAdsAnalyticsResponse,
)
from ..net.transport.serializer import Serializer
from ..net.transport.peal_response import PealResponse, PealMetadata
from ..net.transport.http_response import HttpResponse
from ..net.transport.api_error import ApiError
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import PealEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class AnalyticsClient(BaseService):
    """
    Fern-style resource client for AnalyticsClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._list_account_metrics_config: SdkConfig = {}
        self._list_paid_ad_metrics_config: SdkConfig = {}
        self._get_delta_config: SdkConfig = {}
        self._list_post_metrics_config: SdkConfig = {}
        self._get_config: SdkConfig = {}

    def set_list_account_metrics_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list_account_metrics.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_account_metrics_config = config
        return self

    def set_list_paid_ad_metrics_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list_paid_ad_metrics.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_paid_ad_metrics_config = config
        return self

    def set_get_delta_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get_delta.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_delta_config = config
        return self

    def set_list_post_metrics_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list_post_metrics.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_post_metrics_config = config
        return self

    def set_get_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_config = config
        return self

    @property
    def with_raw_response(self) -> "RawAnalyticsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawAnalyticsClient(self)

    @cast_models
    def list_account_metrics(
        self,
        *,
        connection_id: Optional[str] = SENTINEL,
        cursor: Optional[str] = SENTINEL,
        limit: Optional[str] = SENTINEL,
        platform: Optional[str] = SENTINEL,
        profile_id: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PealResponse[OrganicAccountsAnalyticsResponse]:
        """
        Returns followers and totals for each account. A metric the network doesn't provide is `null`.

        Parameters
        ----------
        connection_id : typing.Optional[str]

        cursor : typing.Optional[str]

        limit : typing.Optional[str]

        platform : typing.Optional[str]

        profile_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PealResponse[OrganicAccountsAnalyticsResponse]
            Strictly organic account-level analytics snapshots.

        Examples
        --------
        from peal_social import Peal

        client = Peal(
            token="YOUR_TOKEN",
        )
        client.analytics.list_account_metrics(
            connection_id="connectionId",
            cursor="cursor",
            limit="limit",
            platform="platform",
            profile_id="profileId",
        )
        """

        Validator(str).is_optional().is_nullable().validate(
            connection_id, "connection_id"
        )
        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")
        Validator(str).is_optional().is_nullable().validate(limit, "limit")
        Validator(str).is_optional().is_nullable().validate(platform, "platform")
        Validator(str).is_optional().is_nullable().validate(profile_id, "profile_id")

        resolved_config = self._get_resolved_config(
            self._list_account_metrics_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/analytics/accounts",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .add_query("connectionId", connection_id)
            .add_query("cursor", cursor)
            .add_query("limit", limit)
            .add_query("platform", platform)
            .add_query("profileId", profile_id)
            .add_error(400, ApiBadRequestErrorEncoded)
            .add_error(404, ApiNotFoundErrorEncoded)
            .add_error(409, ApiConflictErrorEncoded)
            .add_error(503, ApiServiceUnavailableErrorEncoded)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return PealResponse(
            data=(
                None
                if response in (b"", "")
                else (
                    OrganicAccountsAnalyticsResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(OrganicAccountsAnalyticsResponse, response)
                )
            ),
            raw=self._last_response.raw,
            metadata=PealMetadata(
                headers=self._last_response.headers, status_code=status
            ),
        )

    @cast_models
    def list_paid_ad_metrics(
        self,
        *,
        ad_account_id: Optional[str] = SENTINEL,
        cursor: Optional[str] = SENTINEL,
        limit: Optional[str] = SENTINEL,
        network: Optional[str] = SENTINEL,
        profile_id: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PealResponse[PaidAdsAnalyticsResponse]:
        """
        Returns daily ad results. Amounts are in the ad account's currency, in its smallest unit.

        Parameters
        ----------
        ad_account_id : typing.Optional[str]

        cursor : typing.Optional[str]

        limit : typing.Optional[str]

        network : typing.Optional[str]

        profile_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PealResponse[PaidAdsAnalyticsResponse]
            Strictly paid ad campaign/adset/ad daily metrics (requires `ads:read` scope).

        Examples
        --------
        from peal_social import Peal

        client = Peal(
            token="YOUR_TOKEN",
        )
        client.analytics.list_paid_ad_metrics(
            ad_account_id="adAccountId",
            cursor="cursor",
            limit="limit",
            network="network",
            profile_id="profileId",
        )
        """

        Validator(str).is_optional().is_nullable().validate(
            ad_account_id, "ad_account_id"
        )
        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")
        Validator(str).is_optional().is_nullable().validate(limit, "limit")
        Validator(str).is_optional().is_nullable().validate(network, "network")
        Validator(str).is_optional().is_nullable().validate(profile_id, "profile_id")

        resolved_config = self._get_resolved_config(
            self._list_paid_ad_metrics_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/analytics/ads",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .add_query("adAccountId", ad_account_id)
            .add_query("cursor", cursor)
            .add_query("limit", limit)
            .add_query("network", network)
            .add_query("profileId", profile_id)
            .add_error(400, ApiBadRequestErrorEncoded)
            .add_error(404, ApiNotFoundErrorEncoded)
            .add_error(409, ApiConflictErrorEncoded)
            .add_error(503, ApiServiceUnavailableErrorEncoded)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return PealResponse(
            data=(
                None
                if response in (b"", "")
                else (
                    PaidAdsAnalyticsResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(PaidAdsAnalyticsResponse, response)
                )
            ),
            raw=self._last_response.raw,
            metadata=PealMetadata(
                headers=self._last_response.headers, status_code=status
            ),
        )

    @cast_models
    def get_delta(
        self,
        *,
        ad_account_id: Optional[str] = SENTINEL,
        connection_id: Optional[str] = SENTINEL,
        limit: Optional[str] = SENTINEL,
        profile_id: Optional[str] = SENTINEL,
        since: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PealResponse[GetDeltaAnalyticsResponse]:
        """
        Returns rows added or updated since a cursor. Leave out `since` to start from the beginning. Without the `ads:read` scope, ad results are left out.

        Parameters
        ----------
        ad_account_id : typing.Optional[str]

        connection_id : typing.Optional[str]

        limit : typing.Optional[str]

        profile_id : typing.Optional[str]

        since : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PealResponse[GetDeltaAnalyticsResponse]
            Success

        Examples
        --------
        from peal_social import Peal

        client = Peal(
            token="YOUR_TOKEN",
        )
        client.analytics.get_delta(
            ad_account_id="adAccountId",
            connection_id="connectionId",
            limit="limit",
            profile_id="profileId",
            since="since",
        )
        """

        Validator(str).is_optional().is_nullable().validate(
            ad_account_id, "ad_account_id"
        )
        Validator(str).is_optional().is_nullable().validate(
            connection_id, "connection_id"
        )
        Validator(str).is_optional().is_nullable().validate(limit, "limit")
        Validator(str).is_optional().is_nullable().validate(profile_id, "profile_id")
        Validator(str).is_optional().is_nullable().validate(since, "since")

        resolved_config = self._get_resolved_config(
            self._get_delta_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/analytics/delta",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .add_query("adAccountId", ad_account_id)
            .add_query("connectionId", connection_id)
            .add_query("limit", limit)
            .add_query("profileId", profile_id)
            .add_query("since", since)
            .add_error(400, ApiBadRequestErrorEncoded)
            .add_error(404, ApiNotFoundErrorEncoded)
            .add_error(409, ApiConflictErrorEncoded)
            .add_error(503, ApiServiceUnavailableErrorEncoded)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return PealResponse(
            data=(
                None
                if response in (b"", "")
                else (
                    GetDeltaAnalyticsResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(GetDeltaAnalyticsResponse, response)
                )
            ),
            raw=self._last_response.raw,
            metadata=PealMetadata(
                headers=self._last_response.headers, status_code=status
            ),
        )

    @cast_models
    def list_post_metrics(
        self,
        *,
        connection_id: Optional[str] = SENTINEL,
        cursor: Optional[str] = SENTINEL,
        limit: Optional[str] = SENTINEL,
        platform: Optional[str] = SENTINEL,
        profile_id: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> PealResponse[
        Union[OrganicPostsAnalyticsReadyResponse, AnalyticsBackfillPendingResponse]
    ]:
        """
        Returns results for each post. A metric the network doesn't provide is `null`. While a new account's history loads, the response is `202`.

        Parameters
        ----------
        connection_id : typing.Optional[str]

        cursor : typing.Optional[str]

        limit : typing.Optional[str]

        platform : typing.Optional[str]

        profile_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PealResponse[typing.Union[OrganicPostsAnalyticsReadyResponse, AnalyticsBackfillPendingResponse]]
            Strictly organic post-level analytics snapshots (unavailable metrics are null).

        Examples
        --------
        from peal_social import Peal

        client = Peal(
            token="YOUR_TOKEN",
        )
        client.analytics.list_post_metrics(
            connection_id="connectionId",
            cursor="cursor",
            limit="limit",
            platform="platform",
            profile_id="profileId",
        )
        """

        Validator(str).is_optional().is_nullable().validate(
            connection_id, "connection_id"
        )
        Validator(str).is_optional().is_nullable().validate(cursor, "cursor")
        Validator(str).is_optional().is_nullable().validate(limit, "limit")
        Validator(str).is_optional().is_nullable().validate(platform, "platform")
        Validator(str).is_optional().is_nullable().validate(profile_id, "profile_id")

        resolved_config = self._get_resolved_config(
            self._list_post_metrics_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/analytics/posts",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .add_query("connectionId", connection_id)
            .add_query("cursor", cursor)
            .add_query("limit", limit)
            .add_query("platform", platform)
            .add_query("profileId", profile_id)
            .add_error(400, ApiBadRequestErrorEncoded)
            .add_error(404, ApiNotFoundErrorEncoded)
            .add_error(409, ApiConflictErrorEncoded)
            .add_error(503, ApiServiceUnavailableErrorEncoded)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        if status in {200, 202} and response in (b"", ""):
            return PealResponse(
                data=None,
                raw=self._last_response.raw,
                metadata=PealMetadata(
                    headers=self._last_response.headers, status_code=status
                ),
            )
        if status == 200:
            return PealResponse(
                data=(
                    None
                    if response in (b"", "")
                    else (
                        OrganicPostsAnalyticsReadyResponse.model_validate(response)
                        if should_validate_response(resolved_config)
                        else construct_lenient(
                            OrganicPostsAnalyticsReadyResponse, response
                        )
                    )
                ),
                raw=self._last_response.raw,
                metadata=PealMetadata(
                    headers=self._last_response.headers, status_code=status
                ),
            )
        if status == 202:
            return PealResponse(
                data=(
                    None
                    if response in (b"", "")
                    else (
                        AnalyticsBackfillPendingResponse.model_validate(response)
                        if should_validate_response(resolved_config)
                        else construct_lenient(
                            AnalyticsBackfillPendingResponse, response
                        )
                    )
                ),
                raw=self._last_response.raw,
                metadata=PealMetadata(
                    headers=self._last_response.headers, status_code=status
                ),
            )
        raise ApiError(
            "Error on deserializing the response.", status_code=status, body=response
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
    ) -> PealResponse[GetAnalyticsResponse]:
        """
        Returns post results and ad results for the workspace, kept separate.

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
        PealResponse[GetAnalyticsResponse]
            Success

        Examples
        --------
        from peal_social import Peal

        client = Peal(
            token="YOUR_TOKEN",
        )
        client.analytics.get(
            key="key",
            stream="stream",
            version=2,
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
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/WorkspaceAnalytics/{{key}}",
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
                    GetAnalyticsResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(GetAnalyticsResponse, response)
                )
            ),
            raw=self._last_response.raw,
            metadata=PealMetadata(
                headers=self._last_response.headers, status_code=status
            ),
        )


class RawAnalyticsClient:
    """
    Raw-response client for AnalyticsClient.

    Each method delegates to the matching :class:`AnalyticsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: AnalyticsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def list_account_metrics(
        self,
        *,
        connection_id: Optional[str] = SENTINEL,
        cursor: Optional[str] = SENTINEL,
        limit: Optional[str] = SENTINEL,
        platform: Optional[str] = SENTINEL,
        profile_id: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PealResponse[OrganicAccountsAnalyticsResponse]]:
        data = AnalyticsClient.list_account_metrics(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "connection_id": connection_id,
                        "cursor": cursor,
                        "limit": limit,
                        "platform": platform,
                        "profile_id": profile_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def list_paid_ad_metrics(
        self,
        *,
        ad_account_id: Optional[str] = SENTINEL,
        cursor: Optional[str] = SENTINEL,
        limit: Optional[str] = SENTINEL,
        network: Optional[str] = SENTINEL,
        profile_id: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PealResponse[PaidAdsAnalyticsResponse]]:
        data = AnalyticsClient.list_paid_ad_metrics(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "ad_account_id": ad_account_id,
                        "cursor": cursor,
                        "limit": limit,
                        "network": network,
                        "profile_id": profile_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get_delta(
        self,
        *,
        ad_account_id: Optional[str] = SENTINEL,
        connection_id: Optional[str] = SENTINEL,
        limit: Optional[str] = SENTINEL,
        profile_id: Optional[str] = SENTINEL,
        since: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PealResponse[GetDeltaAnalyticsResponse]]:
        data = AnalyticsClient.get_delta(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "ad_account_id": ad_account_id,
                        "connection_id": connection_id,
                        "limit": limit,
                        "profile_id": profile_id,
                        "since": since,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def list_post_metrics(
        self,
        *,
        connection_id: Optional[str] = SENTINEL,
        cursor: Optional[str] = SENTINEL,
        limit: Optional[str] = SENTINEL,
        platform: Optional[str] = SENTINEL,
        profile_id: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[
        PealResponse[
            Union[OrganicPostsAnalyticsReadyResponse, AnalyticsBackfillPendingResponse]
        ]
    ]:
        data = AnalyticsClient.list_post_metrics(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "connection_id": connection_id,
                        "cursor": cursor,
                        "limit": limit,
                        "platform": platform,
                        "profile_id": profile_id,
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
    ) -> HttpResponse[PealResponse[GetAnalyticsResponse]]:
        data = AnalyticsClient.get(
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


class AsyncAnalyticsClient(AnalyticsClient):
    """
    Async wrapper for AnalyticsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawAnalyticsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawAnalyticsClient(self)

    def list_account_metrics(  # type: ignore[override]
        self,
        *,
        connection_id: Optional[str] = SENTINEL,
        cursor: Optional[str] = SENTINEL,
        limit: Optional[str] = SENTINEL,
        platform: Optional[str] = SENTINEL,
        profile_id: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[OrganicAccountsAnalyticsResponse]:
        """
        Returns followers and totals for each account. A metric the network doesn't provide is `null`.

        Parameters
        ----------
        connection_id : typing.Optional[str]

        cursor : typing.Optional[str]

        limit : typing.Optional[str]

        platform : typing.Optional[str]

        profile_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrganicAccountsAnalyticsResponse
            Strictly organic account-level analytics snapshots.

        Examples
        --------
        import asyncio

        from peal_social import AsyncPeal

        client = AsyncPeal(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.analytics.list_account_metrics(
                connection_id="connectionId",
                cursor="cursor",
                limit="limit",
                platform="platform",
                profile_id="profileId",
            )


        asyncio.run(main())
        """
        return to_async(super().list_account_metrics)(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "connection_id": connection_id,
                        "cursor": cursor,
                        "limit": limit,
                        "platform": platform,
                        "profile_id": profile_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def list_paid_ad_metrics(  # type: ignore[override]
        self,
        *,
        ad_account_id: Optional[str] = SENTINEL,
        cursor: Optional[str] = SENTINEL,
        limit: Optional[str] = SENTINEL,
        network: Optional[str] = SENTINEL,
        profile_id: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[PaidAdsAnalyticsResponse]:
        """
        Returns daily ad results. Amounts are in the ad account's currency, in its smallest unit.

        Parameters
        ----------
        ad_account_id : typing.Optional[str]

        cursor : typing.Optional[str]

        limit : typing.Optional[str]

        network : typing.Optional[str]

        profile_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PaidAdsAnalyticsResponse
            Strictly paid ad campaign/adset/ad daily metrics (requires `ads:read` scope).

        Examples
        --------
        import asyncio

        from peal_social import AsyncPeal

        client = AsyncPeal(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.analytics.list_paid_ad_metrics(
                ad_account_id="adAccountId",
                cursor="cursor",
                limit="limit",
                network="network",
                profile_id="profileId",
            )


        asyncio.run(main())
        """
        return to_async(super().list_paid_ad_metrics)(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "ad_account_id": ad_account_id,
                        "cursor": cursor,
                        "limit": limit,
                        "network": network,
                        "profile_id": profile_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get_delta(  # type: ignore[override]
        self,
        *,
        ad_account_id: Optional[str] = SENTINEL,
        connection_id: Optional[str] = SENTINEL,
        limit: Optional[str] = SENTINEL,
        profile_id: Optional[str] = SENTINEL,
        since: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[GetDeltaAnalyticsResponse]:
        """
        Returns rows added or updated since a cursor. Leave out `since` to start from the beginning. Without the `ads:read` scope, ad results are left out.

        Parameters
        ----------
        ad_account_id : typing.Optional[str]

        connection_id : typing.Optional[str]

        limit : typing.Optional[str]

        profile_id : typing.Optional[str]

        since : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetDeltaAnalyticsResponse
            Success

        Examples
        --------
        import asyncio

        from peal_social import AsyncPeal

        client = AsyncPeal(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.analytics.get_delta(
                ad_account_id="adAccountId",
                connection_id="connectionId",
                limit="limit",
                profile_id="profileId",
                since="since",
            )


        asyncio.run(main())
        """
        return to_async(super().get_delta)(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "ad_account_id": ad_account_id,
                        "connection_id": connection_id,
                        "limit": limit,
                        "profile_id": profile_id,
                        "since": since,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def list_post_metrics(  # type: ignore[override]
        self,
        *,
        connection_id: Optional[str] = SENTINEL,
        cursor: Optional[str] = SENTINEL,
        limit: Optional[str] = SENTINEL,
        platform: Optional[str] = SENTINEL,
        profile_id: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[
        Union[OrganicPostsAnalyticsReadyResponse, AnalyticsBackfillPendingResponse]
    ]:
        """
        Returns results for each post. A metric the network doesn't provide is `null`. While a new account's history loads, the response is `202`.

        Parameters
        ----------
        connection_id : typing.Optional[str]

        cursor : typing.Optional[str]

        limit : typing.Optional[str]

        platform : typing.Optional[str]

        profile_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Union[OrganicPostsAnalyticsReadyResponse, AnalyticsBackfillPendingResponse]
            Strictly organic post-level analytics snapshots (unavailable metrics are null).

        Examples
        --------
        import asyncio

        from peal_social import AsyncPeal

        client = AsyncPeal(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.analytics.list_post_metrics(
                connection_id="connectionId",
                cursor="cursor",
                limit="limit",
                platform="platform",
                profile_id="profileId",
            )


        asyncio.run(main())
        """
        return to_async(super().list_post_metrics)(
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "connection_id": connection_id,
                        "cursor": cursor,
                        "limit": limit,
                        "platform": platform,
                        "profile_id": profile_id,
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
    ) -> Awaitable[GetAnalyticsResponse]:
        """
        Returns post results and ad results for the workspace, kept separate.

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
        GetAnalyticsResponse
            Success

        Examples
        --------
        import asyncio

        from peal_social import AsyncPeal

        client = AsyncPeal(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.analytics.get(
                key="key",
                stream="stream",
                version=2,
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


class AsyncRawAnalyticsClient:
    """
    Async raw-response client for AsyncAnalyticsClient.
    """

    def __init__(self, client: AsyncAnalyticsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def list_account_metrics(
        self,
        *,
        connection_id: Optional[str] = SENTINEL,
        cursor: Optional[str] = SENTINEL,
        limit: Optional[str] = SENTINEL,
        platform: Optional[str] = SENTINEL,
        profile_id: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PealResponse[OrganicAccountsAnalyticsResponse]]:
        data = await AsyncAnalyticsClient.list_account_metrics(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "connection_id": connection_id,
                        "cursor": cursor,
                        "limit": limit,
                        "platform": platform,
                        "profile_id": profile_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def list_paid_ad_metrics(
        self,
        *,
        ad_account_id: Optional[str] = SENTINEL,
        cursor: Optional[str] = SENTINEL,
        limit: Optional[str] = SENTINEL,
        network: Optional[str] = SENTINEL,
        profile_id: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PealResponse[PaidAdsAnalyticsResponse]]:
        data = await AsyncAnalyticsClient.list_paid_ad_metrics(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "ad_account_id": ad_account_id,
                        "cursor": cursor,
                        "limit": limit,
                        "network": network,
                        "profile_id": profile_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get_delta(
        self,
        *,
        ad_account_id: Optional[str] = SENTINEL,
        connection_id: Optional[str] = SENTINEL,
        limit: Optional[str] = SENTINEL,
        profile_id: Optional[str] = SENTINEL,
        since: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[PealResponse[GetDeltaAnalyticsResponse]]:
        data = await AsyncAnalyticsClient.get_delta(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "ad_account_id": ad_account_id,
                        "connection_id": connection_id,
                        "limit": limit,
                        "profile_id": profile_id,
                        "since": since,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def list_post_metrics(
        self,
        *,
        connection_id: Optional[str] = SENTINEL,
        cursor: Optional[str] = SENTINEL,
        limit: Optional[str] = SENTINEL,
        platform: Optional[str] = SENTINEL,
        profile_id: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[
        PealResponse[
            Union[OrganicPostsAnalyticsReadyResponse, AnalyticsBackfillPendingResponse]
        ]
    ]:
        data = await AsyncAnalyticsClient.list_post_metrics(
            self._client,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "connection_id": connection_id,
                        "cursor": cursor,
                        "limit": limit,
                        "platform": platform,
                        "profile_id": profile_id,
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
    ) -> HttpResponse[PealResponse[GetAnalyticsResponse]]:
        data = await AsyncAnalyticsClient.get(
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
