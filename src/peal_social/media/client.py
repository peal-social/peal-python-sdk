from typing import Any, Optional, cast as _typing_cast, List, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types.utils.base_model import build_request_model
from ..types.reserve_upload_unprocessable_entity_response import (
    ReserveUploadUnprocessableEntityResponse_adapter,
)
from ..types.mark_ready_unprocessable_entity_response import (
    MarkReadyUnprocessableEntityResponse_adapter,
)
from ..types.delete_unprocessable_entity_response import (
    DeleteUnprocessableEntityResponse_adapter,
)
from ..types import (
    AbortUploadMediaResponse,
    ApiBadRequestErrorEncoded,
    ApiConflictErrorEncoded,
    ApiForbiddenErrorEncoded,
    ApiNotFoundErrorEncoded,
    ApiServiceUnavailableErrorEncoded,
    ApiUnauthorizedErrorEncoded,
    CommandReceipt,
    CompleteMediaUploadRequest,
    CompleteUploadMediaResponse,
    ConsistencyMode,
    DeleteMediaAssetRequest,
    DeleteUnprocessableEntityResponse,
    ForbiddenEncoded,
    FromUrlMediaResponse,
    IngestMediaFromUrlRequest,
    InitiateMediaUploadRequest,
    InitiateUploadMediaResponse,
    MarkMediaReadyRequest,
    MarkReadyUnprocessableEntityResponse,
    MediaType,
    NotSignedInEncoded,
    ReserveMediaUploadRequest,
    ReserveMediaUploadResponse,
    ReserveUploadUnprocessableEntityResponse,
    ResignMediaPartsRequest,
    ResignUploadPartsMediaResponse,
)
from ..requests.reserve_media_upload_input_params import ReserveMediaUploadInputParams
from ..requests.mark_media_ready_input_params import MarkMediaReadyInputParams
from ..requests.delete_media_asset_input_params import DeleteMediaAssetInputParams
from ..requests.complete_media_upload_request_parts_item_params import (
    CompleteMediaUploadRequestPartsItemParams,
)
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import PealEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class MediaClient(BaseService):
    """
    Fern-style resource client for MediaClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._delete_config: SdkConfig = {}
        self._mark_ready_config: SdkConfig = {}
        self._from_url_config: SdkConfig = {}
        self._initiate_upload_config: SdkConfig = {}
        self._abort_upload_config: SdkConfig = {}
        self._complete_upload_config: SdkConfig = {}
        self._resign_upload_parts_config: SdkConfig = {}
        self._reserve_upload_config: SdkConfig = {}

    def set_delete_config(self, config: SdkConfig):
        """
        Sets method-level configuration for delete.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._delete_config = config
        return self

    def set_mark_ready_config(self, config: SdkConfig):
        """
        Sets method-level configuration for mark_ready.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._mark_ready_config = config
        return self

    def set_from_url_config(self, config: SdkConfig):
        """
        Sets method-level configuration for from_url.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._from_url_config = config
        return self

    def set_initiate_upload_config(self, config: SdkConfig):
        """
        Sets method-level configuration for initiate_upload.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._initiate_upload_config = config
        return self

    def set_abort_upload_config(self, config: SdkConfig):
        """
        Sets method-level configuration for abort_upload.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._abort_upload_config = config
        return self

    def set_complete_upload_config(self, config: SdkConfig):
        """
        Sets method-level configuration for complete_upload.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._complete_upload_config = config
        return self

    def set_resign_upload_parts_config(self, config: SdkConfig):
        """
        Sets method-level configuration for resign_upload_parts.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._resign_upload_parts_config = config
        return self

    def set_reserve_upload_config(self, config: SdkConfig):
        """
        Sets method-level configuration for reserve_upload.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._reserve_upload_config = config
        return self

    @property
    def with_raw_response(self) -> "RawMediaClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawMediaClient(self)

    @cast_models
    def delete(
        self,
        *,
        input: DeleteMediaAssetInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CommandReceipt:
        """
        Deletes a file from the media library.

        Parameters
        ----------
        input : DeleteMediaAssetInput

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
        client.media.delete(
            input={
                "media_id": "mediaId",
                "workspace_id": "workspaceId"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._delete_config, request_options
        )

        request_body = build_request_model(
            DeleteMediaAssetRequest,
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
        Validator(DeleteMediaAssetRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/DeleteMediaAsset",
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
    def mark_ready(
        self,
        *,
        input: MarkMediaReadyInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CommandReceipt:
        """
        Marks a reserved file as uploaded and records its size and dimensions. Most integrations should finish uploads with the complete endpoint instead.

        Parameters
        ----------
        input : MarkMediaReadyInput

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
        client.media.mark_ready(
            input={
                "byte_size": 904634348064233,
                "duration_ms": 6808777930434573,
                "height": 1848099974356733,
                "media_id": "mediaId",
                "sha256": "sha256",
                "width": 4783710718658179,
                "workspace_id": "workspaceId"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._mark_ready_config, request_options
        )

        request_body = build_request_model(
            MarkMediaReadyRequest,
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
        Validator(MarkMediaReadyRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/MarkMediaReady",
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
    def from_url(
        self,
        *,
        file_name: str,
        source_url: str,
        mime_type: Optional[MediaType] = SENTINEL,
        profile_id: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> FromUrlMediaResponse:
        """
        Adds a file that's already online. The address has to be public, use HTTPS, and stay available until the post is published.

        Parameters
        ----------
        file_name : str

        source_url : str

        mime_type : typing.Optional[MediaType]
            Supported media MIME types across Peal's 8 social platforms.

        profile_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FromUrlMediaResponse
            Success

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.media.from_url(
            file_name="fileName",
            source_url="sourceUrl",
        )
        """

        resolved_config = self._get_resolved_config(
            self._from_url_config, request_options
        )

        request_body = build_request_model(
            IngestMediaFromUrlRequest,
            file_name=file_name,
            source_url=source_url,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "mime_type": mime_type,
                        "profile_id": profile_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(IngestMediaFromUrlRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/media/from-url",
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
            FromUrlMediaResponse,
            (
                None
                if response in (b"", "")
                else (
                    FromUrlMediaResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(FromUrlMediaResponse, response)
                )
            ),
        )

    @cast_models
    def initiate_upload(
        self,
        *,
        byte_size: int,
        file_name: str,
        mime_type: MediaType,
        multipart: Optional[bool] = SENTINEL,
        part_size_bytes: Optional[int] = SENTINEL,
        profile_id: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> InitiateUploadMediaResponse:
        """
        Returns an address to send your file to. Files over 90 MB are split into parts.

        Parameters
        ----------
        byte_size : int

        file_name : str

        mime_type : MediaType
            Supported media MIME types across Peal's 8 social platforms.

        multipart : typing.Optional[bool]

        part_size_bytes : typing.Optional[int]

        profile_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InitiateUploadMediaResponse
            Success

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.media.initiate_upload(
            byte_size=5979914778377748,
            file_name="fileName",
            mime_type="image/gif",
        )
        """

        resolved_config = self._get_resolved_config(
            self._initiate_upload_config, request_options
        )

        request_body = build_request_model(
            InitiateMediaUploadRequest,
            byte_size=byte_size,
            file_name=file_name,
            mime_type=mime_type,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "multipart": multipart,
                        "part_size_bytes": part_size_bytes,
                        "profile_id": profile_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(InitiateMediaUploadRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/media/uploads",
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
            InitiateUploadMediaResponse,
            (
                None
                if response in (b"", "")
                else (
                    InitiateUploadMediaResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(InitiateUploadMediaResponse, response)
                )
            ),
        )

    @cast_models
    def abort_upload(
        self, media_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> AbortUploadMediaResponse:
        """
        Stops an unfinished upload and removes the parts you've already sent.

        Parameters
        ----------
        media_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AbortUploadMediaResponse
            Success

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.media.abort_upload(
            media_id="mediaId",
        )
        """

        Validator(str).validate(media_id, "media_id")

        resolved_config = self._get_resolved_config(
            self._abort_upload_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/media/uploads/{{mediaId}}",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .add_path("mediaId", media_id)
            .add_error(400, ApiBadRequestErrorEncoded)
            .add_error(404, ApiNotFoundErrorEncoded)
            .add_error(409, ApiConflictErrorEncoded)
            .add_error(503, ApiServiceUnavailableErrorEncoded)
            .serialize()
            .set_method("DELETE")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            AbortUploadMediaResponse,
            (
                None
                if response in (b"", "")
                else (
                    AbortUploadMediaResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(AbortUploadMediaResponse, response)
                )
            ),
        )

    @cast_models
    def complete_upload(
        self,
        media_id: str,
        *,
        parts: Optional[List[CompleteMediaUploadRequestPartsItemParams]] = SENTINEL,
        sha256: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CompleteUploadMediaResponse:
        """
        Marks the file as ready to use in posts. For a file sent in parts, include each part's `etag`.

        Parameters
        ----------
        media_id : str

        parts : typing.Optional[typing.Sequence[CompleteMediaUploadRequestPartsItem]]

        sha256 : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CompleteUploadMediaResponse
            Success

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.media.complete_upload(
            media_id="mediaId",
        )
        """

        Validator(str).validate(media_id, "media_id")

        resolved_config = self._get_resolved_config(
            self._complete_upload_config, request_options
        )

        request_body = build_request_model(
            CompleteMediaUploadRequest,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"parts": parts, "sha256": sha256}.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(CompleteMediaUploadRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/media/uploads/{{mediaId}}/complete",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .add_path("mediaId", media_id)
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
            CompleteUploadMediaResponse,
            (
                None
                if response in (b"", "")
                else (
                    CompleteUploadMediaResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CompleteUploadMediaResponse, response)
                )
            ),
        )

    @cast_models
    def resign_upload_parts(
        self,
        media_id: str,
        *,
        part_numbers: List[int],
        request_options: Optional[RequestOptions] = None,
    ) -> ResignUploadPartsMediaResponse:
        """
        Returns new addresses for parts of a large upload whose addresses have expired.

        Parameters
        ----------
        media_id : str

        part_numbers : typing.Sequence[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResignUploadPartsMediaResponse
            Success

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.media.resign_upload_parts(
            media_id="mediaId",
            part_numbers=[
                6040074939669672
            ],
        )
        """

        Validator(str).validate(media_id, "media_id")

        resolved_config = self._get_resolved_config(
            self._resign_upload_parts_config, request_options
        )

        request_body = build_request_model(
            ResignMediaPartsRequest, part_numbers=part_numbers
        )
        Validator(ResignMediaPartsRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/media/uploads/{{mediaId}}/parts/resign",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .add_path("mediaId", media_id)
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
            ResignUploadPartsMediaResponse,
            (
                None
                if response in (b"", "")
                else (
                    ResignUploadPartsMediaResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ResignUploadPartsMediaResponse, response)
                )
            ),
        )

    @cast_models
    def reserve_upload(
        self,
        *,
        input: ReserveMediaUploadInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ReserveMediaUploadResponse:
        """
        Registers a file before it's uploaded. Most integrations should start uploads with the uploads endpoint instead, which also returns an address to send the file to.

        Parameters
        ----------
        input : ReserveMediaUploadInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReserveMediaUploadResponse
            Command accepted and committed to the event log.

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.media.reserve_upload(
            command_id="cmd_reserve_media_01",
            input={
                "byte_size": 28400000,
                "content_type": "video/mp4",
                "file_name": "warehouse-reel-v3-original.mp4",
                "media_id": "med_reel_q4",
                "storage_key": "ws_northstar/med_reel_q4/warehouse-reel-v3-original.mp4",
                "workspace_id": "ws_northstar"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._reserve_upload_config, request_options
        )

        request_body = build_request_model(
            ReserveMediaUploadRequest,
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
        Validator(ReserveMediaUploadRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/ReserveMediaUpload",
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
            ReserveMediaUploadResponse,
            (
                None
                if response in (b"", "")
                else (
                    ReserveMediaUploadResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ReserveMediaUploadResponse, response)
                )
            ),
        )


class RawMediaClient:
    """
    Raw-response client for MediaClient.

    Each method delegates to the matching :class:`MediaClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: MediaClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def delete(
        self,
        *,
        input: DeleteMediaAssetInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = MediaClient.delete(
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

    def mark_ready(
        self,
        *,
        input: MarkMediaReadyInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = MediaClient.mark_ready(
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

    def from_url(
        self,
        *,
        file_name: str,
        source_url: str,
        mime_type: Optional[MediaType] = SENTINEL,
        profile_id: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[FromUrlMediaResponse]:
        data = MediaClient.from_url(
            self._client,
            file_name=file_name,
            source_url=source_url,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "mime_type": mime_type,
                        "profile_id": profile_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def initiate_upload(
        self,
        *,
        byte_size: int,
        file_name: str,
        mime_type: MediaType,
        multipart: Optional[bool] = SENTINEL,
        part_size_bytes: Optional[int] = SENTINEL,
        profile_id: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[InitiateUploadMediaResponse]:
        data = MediaClient.initiate_upload(
            self._client,
            byte_size=byte_size,
            file_name=file_name,
            mime_type=mime_type,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "multipart": multipart,
                        "part_size_bytes": part_size_bytes,
                        "profile_id": profile_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def abort_upload(
        self, media_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[AbortUploadMediaResponse]:
        data = MediaClient.abort_upload(
            self._client, media_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def complete_upload(
        self,
        media_id: str,
        *,
        parts: Optional[List[CompleteMediaUploadRequestPartsItemParams]] = SENTINEL,
        sha256: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CompleteUploadMediaResponse]:
        data = MediaClient.complete_upload(
            self._client,
            media_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"parts": parts, "sha256": sha256}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def resign_upload_parts(
        self,
        media_id: str,
        *,
        part_numbers: List[int],
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ResignUploadPartsMediaResponse]:
        data = MediaClient.resign_upload_parts(
            self._client,
            media_id,
            part_numbers=part_numbers,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def reserve_upload(
        self,
        *,
        input: ReserveMediaUploadInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReserveMediaUploadResponse]:
        data = MediaClient.reserve_upload(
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


class AsyncMediaClient(MediaClient):
    """
    Async wrapper for MediaClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawMediaClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawMediaClient(self)

    def delete(  # type: ignore[override]
        self,
        *,
        input: DeleteMediaAssetInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CommandReceipt]:
        """
        Deletes a file from the media library.

        Parameters
        ----------
        input : DeleteMediaAssetInput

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
            await client.media.delete(
                input={
                    "media_id": "mediaId",
                    "workspace_id": "workspaceId"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().delete)(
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

    def mark_ready(  # type: ignore[override]
        self,
        *,
        input: MarkMediaReadyInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CommandReceipt]:
        """
        Marks a reserved file as uploaded and records its size and dimensions. Most integrations should finish uploads with the complete endpoint instead.

        Parameters
        ----------
        input : MarkMediaReadyInput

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
            await client.media.mark_ready(
                input={
                    "byte_size": 904634348064233,
                    "duration_ms": 6808777930434573,
                    "height": 1848099974356733,
                    "media_id": "mediaId",
                    "sha256": "sha256",
                    "width": 4783710718658179,
                    "workspace_id": "workspaceId"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().mark_ready)(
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

    def from_url(  # type: ignore[override]
        self,
        *,
        file_name: str,
        source_url: str,
        mime_type: Optional[MediaType] = SENTINEL,
        profile_id: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[FromUrlMediaResponse]:
        """
        Adds a file that's already online. The address has to be public, use HTTPS, and stay available until the post is published.

        Parameters
        ----------
        file_name : str

        source_url : str

        mime_type : typing.Optional[MediaType]
            Supported media MIME types across Peal's 8 social platforms.

        profile_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FromUrlMediaResponse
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
            await client.media.from_url(
                file_name="fileName",
                source_url="sourceUrl",
            )


        asyncio.run(main())
        """
        return to_async(super().from_url)(
            file_name=file_name,
            source_url=source_url,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "mime_type": mime_type,
                        "profile_id": profile_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def initiate_upload(  # type: ignore[override]
        self,
        *,
        byte_size: int,
        file_name: str,
        mime_type: MediaType,
        multipart: Optional[bool] = SENTINEL,
        part_size_bytes: Optional[int] = SENTINEL,
        profile_id: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[InitiateUploadMediaResponse]:
        """
        Returns an address to send your file to. Files over 90 MB are split into parts.

        Parameters
        ----------
        byte_size : int

        file_name : str

        mime_type : MediaType
            Supported media MIME types across Peal's 8 social platforms.

        multipart : typing.Optional[bool]

        part_size_bytes : typing.Optional[int]

        profile_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InitiateUploadMediaResponse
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
            await client.media.initiate_upload(
                byte_size=5979914778377748,
                file_name="fileName",
                mime_type="image/gif",
            )


        asyncio.run(main())
        """
        return to_async(super().initiate_upload)(
            byte_size=byte_size,
            file_name=file_name,
            mime_type=mime_type,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "multipart": multipart,
                        "part_size_bytes": part_size_bytes,
                        "profile_id": profile_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def abort_upload(  # type: ignore[override]
        self, media_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[AbortUploadMediaResponse]:
        """
        Stops an unfinished upload and removes the parts you've already sent.

        Parameters
        ----------
        media_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AbortUploadMediaResponse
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
            await client.media.abort_upload(
                media_id="mediaId",
            )


        asyncio.run(main())
        """
        return to_async(super().abort_upload)(media_id, request_options=request_options)

    def complete_upload(  # type: ignore[override]
        self,
        media_id: str,
        *,
        parts: Optional[List[CompleteMediaUploadRequestPartsItemParams]] = SENTINEL,
        sha256: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CompleteUploadMediaResponse]:
        """
        Marks the file as ready to use in posts. For a file sent in parts, include each part's `etag`.

        Parameters
        ----------
        media_id : str

        parts : typing.Optional[typing.Sequence[CompleteMediaUploadRequestPartsItem]]

        sha256 : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CompleteUploadMediaResponse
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
            await client.media.complete_upload(
                media_id="mediaId",
            )


        asyncio.run(main())
        """
        return to_async(super().complete_upload)(
            media_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"parts": parts, "sha256": sha256}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def resign_upload_parts(  # type: ignore[override]
        self,
        media_id: str,
        *,
        part_numbers: List[int],
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ResignUploadPartsMediaResponse]:
        """
        Returns new addresses for parts of a large upload whose addresses have expired.

        Parameters
        ----------
        media_id : str

        part_numbers : typing.Sequence[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResignUploadPartsMediaResponse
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
            await client.media.resign_upload_parts(
                media_id="mediaId",
                part_numbers=[
                    6040074939669672
                ],
            )


        asyncio.run(main())
        """
        return to_async(super().resign_upload_parts)(
            media_id, part_numbers=part_numbers, request_options=request_options
        )

    def reserve_upload(  # type: ignore[override]
        self,
        *,
        input: ReserveMediaUploadInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ReserveMediaUploadResponse]:
        """
        Registers a file before it's uploaded. Most integrations should start uploads with the uploads endpoint instead, which also returns an address to send the file to.

        Parameters
        ----------
        input : ReserveMediaUploadInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReserveMediaUploadResponse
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
            await client.media.reserve_upload(
                command_id="cmd_reserve_media_01",
                input={
                    "byte_size": 28400000,
                    "content_type": "video/mp4",
                    "file_name": "warehouse-reel-v3-original.mp4",
                    "media_id": "med_reel_q4",
                    "storage_key": "ws_northstar/med_reel_q4/warehouse-reel-v3-original.mp4",
                    "workspace_id": "ws_northstar"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().reserve_upload)(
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


class AsyncRawMediaClient:
    """
    Async raw-response client for AsyncMediaClient.
    """

    def __init__(self, client: AsyncMediaClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def delete(
        self,
        *,
        input: DeleteMediaAssetInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = await AsyncMediaClient.delete(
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

    async def mark_ready(
        self,
        *,
        input: MarkMediaReadyInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = await AsyncMediaClient.mark_ready(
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

    async def from_url(
        self,
        *,
        file_name: str,
        source_url: str,
        mime_type: Optional[MediaType] = SENTINEL,
        profile_id: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[FromUrlMediaResponse]:
        data = await AsyncMediaClient.from_url(
            self._client,
            file_name=file_name,
            source_url=source_url,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "mime_type": mime_type,
                        "profile_id": profile_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def initiate_upload(
        self,
        *,
        byte_size: int,
        file_name: str,
        mime_type: MediaType,
        multipart: Optional[bool] = SENTINEL,
        part_size_bytes: Optional[int] = SENTINEL,
        profile_id: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[InitiateUploadMediaResponse]:
        data = await AsyncMediaClient.initiate_upload(
            self._client,
            byte_size=byte_size,
            file_name=file_name,
            mime_type=mime_type,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "multipart": multipart,
                        "part_size_bytes": part_size_bytes,
                        "profile_id": profile_id,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def abort_upload(
        self, media_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[AbortUploadMediaResponse]:
        data = await AsyncMediaClient.abort_upload(
            self._client, media_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def complete_upload(
        self,
        media_id: str,
        *,
        parts: Optional[List[CompleteMediaUploadRequestPartsItemParams]] = SENTINEL,
        sha256: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CompleteUploadMediaResponse]:
        data = await AsyncMediaClient.complete_upload(
            self._client,
            media_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {"parts": parts, "sha256": sha256}.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def resign_upload_parts(
        self,
        media_id: str,
        *,
        part_numbers: List[int],
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ResignUploadPartsMediaResponse]:
        data = await AsyncMediaClient.resign_upload_parts(
            self._client,
            media_id,
            part_numbers=part_numbers,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def reserve_upload(
        self,
        *,
        input: ReserveMediaUploadInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ReserveMediaUploadResponse]:
        data = await AsyncMediaClient.reserve_upload(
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
