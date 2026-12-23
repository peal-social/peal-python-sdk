from typing import Any, Optional, cast as _typing_cast, Generator, List, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types.utils.base_model import build_request_model
from ..types.update_unprocessable_entity_response import (
    UpdateUnprocessableEntityResponse_adapter,
)
from ..types.submit_for_review_unprocessable_entity_response import (
    SubmitForReviewUnprocessableEntityResponse_adapter,
)
from ..types.schedule_unprocessable_entity_response import (
    ScheduleUnprocessableEntityResponse_adapter,
)
from ..types.schedule_forbidden_response import ScheduleForbiddenResponse_adapter
from ..types.review_unprocessable_entity_response import (
    ReviewUnprocessableEntityResponse_adapter,
)
from ..types.review_forbidden_response import ReviewForbiddenResponse_adapter
from ..types.posts_create_unprocessable_entity_response import (
    PostsCreateUnprocessableEntityResponse_adapter,
)
from ..types.cancel_unprocessable_entity_response import (
    CancelUnprocessableEntityResponse_adapter,
)
from ..types import (
    ApiBadRequestErrorEncoded,
    ApiConflictErrorEncoded,
    ApiForbiddenErrorEncoded,
    ApiNotFoundErrorEncoded,
    ApiServiceUnavailableErrorEncoded,
    ApiUnauthorizedErrorEncoded,
    CancelPostRequest,
    CancelUnprocessableEntityResponse,
    CommandReceipt,
    ConsistencyMode,
    ConsistencyTimeoutEncoded,
    CreatePostRequest,
    CreatePostResponse,
    ForbiddenEncoded,
    GetPostsResponse,
    NotSignedInEncoded,
    PostsCreateUnprocessableEntityResponse,
    RetryTargetPostsResponse,
    ReviewForbiddenResponse,
    ReviewPostRequest,
    ReviewUnprocessableEntityResponse,
    ScheduleForbiddenResponse,
    SchedulePostRequest,
    ScheduleUnprocessableEntityResponse,
    SubmitForReviewUnprocessableEntityResponse,
    SubmitPostForReviewRequest,
    UpdatePostRequest,
    UpdateUnprocessableEntityResponse,
    ValidatePostRequest,
    ValidatePostsResponse,
    WatchPostsResponse,
)
from ..requests.validate_post_request_targets_item_params import (
    ValidatePostRequestTargetsItemParams,
)
from ..requests.validate_post_request_parts_item_params import (
    ValidatePostRequestPartsItemParams,
)
from ..requests.update_post_input_params import UpdatePostInputParams
from ..requests.submit_post_for_review_input_params import (
    SubmitPostForReviewInputParams,
)
from ..requests.schedule_post_input_params import SchedulePostInputParams
from ..requests.review_post_input_params import ReviewPostInputParams
from ..requests.create_post_input_params import CreatePostInputParams
from ..requests.cancel_post_input_params import CancelPostInputParams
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


class PostsClient(BaseService):
    """
    Fern-style resource client for PostsClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._cancel_config: SdkConfig = {}
        self._create_config: SdkConfig = {}
        self._retry_target_config: SdkConfig = {}
        self._validate_config: SdkConfig = {}
        self._review_config: SdkConfig = {}
        self._schedule_config: SdkConfig = {}
        self._submit_for_review_config: SdkConfig = {}
        self._update_config: SdkConfig = {}
        self._get_config: SdkConfig = {}
        self._watch_config: SdkConfig = {}

    def set_cancel_config(self, config: SdkConfig):
        """
        Sets method-level configuration for cancel.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._cancel_config = config
        return self

    def set_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._create_config = config
        return self

    def set_retry_target_config(self, config: SdkConfig):
        """
        Sets method-level configuration for retry_target.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._retry_target_config = config
        return self

    def set_validate_config(self, config: SdkConfig):
        """
        Sets method-level configuration for validate.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._validate_config = config
        return self

    def set_review_config(self, config: SdkConfig):
        """
        Sets method-level configuration for review.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._review_config = config
        return self

    def set_schedule_config(self, config: SdkConfig):
        """
        Sets method-level configuration for schedule.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._schedule_config = config
        return self

    def set_submit_for_review_config(self, config: SdkConfig):
        """
        Sets method-level configuration for submit_for_review.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._submit_for_review_config = config
        return self

    def set_update_config(self, config: SdkConfig):
        """
        Sets method-level configuration for update.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._update_config = config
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
    def with_raw_response(self) -> "RawPostsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawPostsClient(self)

    @cast_models
    def cancel(
        self,
        *,
        input: CancelPostInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CommandReceipt:
        """
        Cancels a post that hasn't been published. It can't be undone, and it fails once publishing has started.

        Parameters
        ----------
        input : CancelPostInput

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
        client.posts.cancel(
            input={
                "post_id": "postId",
                "workspace_id": "workspaceId"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._cancel_config, request_options
        )

        request_body = build_request_model(
            CancelPostRequest,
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
        Validator(CancelPostRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/CancelPost",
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
    def create(
        self,
        *,
        input: CreatePostInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CreatePostResponse:
        """
        Saves a new draft for one or more networks. It doesn't check the content, so call the validate endpoint before you schedule.

        Parameters
        ----------
        input : CreatePostInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreatePostResponse
            Command accepted and committed to the event log.

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.posts.create(
            command_id="cmd_create_post_q4_launch",
            consistency="strong",
            input={
                "idempotency_key": "release_2026_12_15",
                "parts": [
                    {
                        "media_ids": [
                            "med_img_03"
                        ],
                        "text": "Our winter blend is back."
                    }
                ],
                "post_id": "post_q4_launch",
                "targets": [
                    {
                        "platform": "linkedin",
                        "social_account_id": "conn_li_northstar",
                        "target_id": "tgt_li_01"
                    },
                    {
                        "platform": "x",
                        "social_account_id": "conn_x_northstar",
                        "target_id": "tgt_x_01"
                    },
                    {
                        "platform": "bluesky",
                        "social_account_id": "conn_bsky_northstar",
                        "target_id": "tgt_bsky_01"
                    }
                ],
                "title": "Peal V2 Launch Announcement",
                "workspace_id": "ws_northstar"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = build_request_model(
            CreatePostRequest,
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
        Validator(CreatePostRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/CreatePost",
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
            CreatePostResponse,
            (
                None
                if response in (b"", "")
                else (
                    CreatePostResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CreatePostResponse, response)
                )
            ),
        )

    @cast_models
    def retry_target(
        self,
        post_id: str,
        target_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> RetryTargetPostsResponse:
        """
        Publishes again to a target that failed. Targets that are already live are left alone.

        Parameters
        ----------
        post_id : str

        target_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RetryTargetPostsResponse
            Success

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.posts.retry_target(
            post_id="postId",
            target_id="targetId",
        )
        """

        Validator(str).validate(post_id, "post_id")
        Validator(str).validate(target_id, "target_id")

        resolved_config = self._get_resolved_config(
            self._retry_target_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/posts/{{postId}}/targets/{{targetId}}/retry",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .add_path("postId", post_id)
            .add_path("targetId", target_id)
            .add_error(400, ApiBadRequestErrorEncoded)
            .add_error(404, ApiNotFoundErrorEncoded)
            .add_error(409, ApiConflictErrorEncoded)
            .add_error(503, ApiServiceUnavailableErrorEncoded)
            .serialize()
            .set_method("POST")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            RetryTargetPostsResponse,
            (
                None
                if response in (b"", "")
                else (
                    RetryTargetPostsResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(RetryTargetPostsResponse, response)
                )
            ),
        )

    @cast_models
    def validate(
        self,
        *,
        parts: List[ValidatePostRequestPartsItemParams],
        targets: List[ValidatePostRequestTargetsItemParams],
        request_options: Optional[RequestOptions] = None,
    ) -> ValidatePostsResponse:
        """
        Checks text and media against each network's rules without saving anything. `issues` would stop the post from publishing; `warnings` wouldn't.

        Parameters
        ----------
        parts : typing.Sequence[ValidatePostRequestPartsItem]

        targets : typing.Sequence[ValidatePostRequestTargetsItem]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ValidatePostsResponse
            Success

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.posts.validate(
            parts=[
                {
                    "text": "text"
                }
            ],
            targets=[
                {
                    "platform": "linkedin",
                    "target_id": "targetId"
                }
            ],
        )
        """

        resolved_config = self._get_resolved_config(
            self._validate_config, request_options
        )

        request_body = build_request_model(
            ValidatePostRequest, parts=parts, targets=targets
        )
        Validator(ValidatePostRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/posts/validate",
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
            ValidatePostsResponse,
            (
                None
                if response in (b"", "")
                else (
                    ValidatePostsResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ValidatePostsResponse, response)
                )
            ),
        )

    @cast_models
    def review(
        self,
        *,
        input: ReviewPostInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CommandReceipt:
        """
        Approves a post, or sends it back to draft with a comment.

        Parameters
        ----------
        input : ReviewPostInput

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
        client.posts.review(
            input={
                "comment": "comment",
                "decision": "approved",
                "post_id": "postId",
                "reviewer_name": "reviewerName",
                "workspace_id": "workspaceId"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._review_config, request_options
        )

        request_body = build_request_model(
            ReviewPostRequest,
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
        Validator(ReviewPostRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/ReviewPost",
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
    def schedule(
        self,
        *,
        input: SchedulePostInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CommandReceipt:
        """
        Sets when a post publishes, in UTC. Use the current time to publish as soon as possible. YouTube posts from an agent or an API key need a person's approval first.

        Parameters
        ----------
        input : SchedulePostInput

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
        client.posts.schedule(
            command_id="cmd_schedule_post_q4_launch",
            consistency="strong",
            input={
                "post_id": "post_q4_launch",
                "scheduled_at": "2026-12-18T15:00:00.000Z",
                "time_zone": "America/New_York",
                "workspace_id": "ws_northstar"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._schedule_config, request_options
        )

        request_body = build_request_model(
            SchedulePostRequest,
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
        Validator(SchedulePostRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/SchedulePost",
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
    def submit_for_review(
        self,
        *,
        input: SubmitPostForReviewInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CommandReceipt:
        """
        Asks an owner or approver to review a draft.

        Parameters
        ----------
        input : SubmitPostForReviewInput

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
        client.posts.submit_for_review(
            input={
                "post_id": "postId",
                "workspace_id": "workspaceId"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._submit_for_review_config, request_options
        )

        request_body = build_request_model(
            SubmitPostForReviewRequest,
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
        Validator(SubmitPostForReviewRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/SubmitPostForReview",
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
    def update(
        self,
        *,
        input: UpdatePostInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CommandReceipt:
        """
        Replaces a post's text, media, and targets. A scheduled or approved post goes back to draft.

        Parameters
        ----------
        input : UpdatePostInput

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
        client.posts.update(
            input={
                "parts": [
                    {
                        "media_ids": [
                            "mediaIds"
                        ],
                        "text": "text"
                    }
                ],
                "post_id": "postId",
                "targets": [
                    {
                        "platform": "linkedin",
                        "social_account_id": "socialAccountId",
                        "target_id": "targetId"
                    }
                ],
                "workspace_id": "workspaceId"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._update_config, request_options
        )

        request_body = build_request_model(
            UpdatePostRequest,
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
        Validator(UpdatePostRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/UpdatePost",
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
    ) -> GetPostsResponse:
        """
        Returns every post in the workspace with its status and targets.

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
        GetPostsResponse
            Success

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.posts.get(
            key="key",
            stream="stream",
            version=3,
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
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/WorkspacePosts/{{key}}",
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
            GetPostsResponse,
            (
                None
                if response in (b"", "")
                else (
                    GetPostsResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(GetPostsResponse, response)
                )
            ),
        )

    @cast_models
    def watch(
        self, key: str, *, request_options: Optional[RequestOptions] = None
    ) -> Stream[WatchPostsResponse]:
        """
        Sends the current posts, then again whenever one changes status.

        Parameters
        ----------
        key : str
            Your workspace's ID, such as `ws_northstar`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Stream[WatchPostsResponse]
            Success

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        response = client.posts.watch(
            key="key",
        )
        for chunk in response:
            print(chunk)
        """

        Validator(str).validate(key, "key")

        resolved_config = self._get_resolved_config(self._watch_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/WorkspacePosts/{{key}}/watch",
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
                            WatchPostsResponse.model_validate, response
                        )
                        if should_validate_response(resolved_config)
                        else deserialize_sse_event(
                            lambda payload: construct_lenient(
                                WatchPostsResponse, payload
                            ),
                            response,
                        )
                    ),
                )

        return Stream(events=lambda: iter_stream_events(_frames(), sse=True))


class RawPostsClient:
    """
    Raw-response client for PostsClient.

    Each method delegates to the matching :class:`PostsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: PostsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def cancel(
        self,
        *,
        input: CancelPostInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = PostsClient.cancel(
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

    def create(
        self,
        *,
        input: CreatePostInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CreatePostResponse]:
        data = PostsClient.create(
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

    def retry_target(
        self,
        post_id: str,
        target_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RetryTargetPostsResponse]:
        data = PostsClient.retry_target(
            self._client, post_id, target_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def validate(
        self,
        *,
        parts: List[ValidatePostRequestPartsItemParams],
        targets: List[ValidatePostRequestTargetsItemParams],
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ValidatePostsResponse]:
        data = PostsClient.validate(
            self._client, parts=parts, targets=targets, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def review(
        self,
        *,
        input: ReviewPostInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = PostsClient.review(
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

    def schedule(
        self,
        *,
        input: SchedulePostInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = PostsClient.schedule(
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

    def submit_for_review(
        self,
        *,
        input: SubmitPostForReviewInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = PostsClient.submit_for_review(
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

    def update(
        self,
        *,
        input: UpdatePostInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = PostsClient.update(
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
    ) -> HttpResponse[GetPostsResponse]:
        data = PostsClient.get(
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
    ) -> HttpResponse[Stream[WatchPostsResponse]]:
        _call_client = self._client._for_one_call()
        data = PostsClient.watch(_call_client, key, request_options=request_options)
        return HttpResponse(
            data=data, response_source=lambda: _call_client._last_response
        )


class AsyncPostsClient(PostsClient):
    """
    Async wrapper for PostsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawPostsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawPostsClient(self)

    def cancel(  # type: ignore[override]
        self,
        *,
        input: CancelPostInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CommandReceipt]:
        """
        Cancels a post that hasn't been published. It can't be undone, and it fails once publishing has started.

        Parameters
        ----------
        input : CancelPostInput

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
            await client.posts.cancel(
                input={
                    "post_id": "postId",
                    "workspace_id": "workspaceId"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().cancel)(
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

    def create(  # type: ignore[override]
        self,
        *,
        input: CreatePostInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CreatePostResponse]:
        """
        Saves a new draft for one or more networks. It doesn't check the content, so call the validate endpoint before you schedule.

        Parameters
        ----------
        input : CreatePostInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreatePostResponse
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
            await client.posts.create(
                command_id="cmd_create_post_q4_launch",
                consistency="strong",
                input={
                    "idempotency_key": "release_2026_12_15",
                    "parts": [
                        {
                            "media_ids": [
                                "med_img_03"
                            ],
                            "text": "Our winter blend is back."
                        }
                    ],
                    "post_id": "post_q4_launch",
                    "targets": [
                        {
                            "platform": "linkedin",
                            "social_account_id": "conn_li_northstar",
                            "target_id": "tgt_li_01"
                        },
                        {
                            "platform": "x",
                            "social_account_id": "conn_x_northstar",
                            "target_id": "tgt_x_01"
                        },
                        {
                            "platform": "bluesky",
                            "social_account_id": "conn_bsky_northstar",
                            "target_id": "tgt_bsky_01"
                        }
                    ],
                    "title": "Peal V2 Launch Announcement",
                    "workspace_id": "ws_northstar"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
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

    def retry_target(  # type: ignore[override]
        self,
        post_id: str,
        target_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[RetryTargetPostsResponse]:
        """
        Publishes again to a target that failed. Targets that are already live are left alone.

        Parameters
        ----------
        post_id : str

        target_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RetryTargetPostsResponse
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
            await client.posts.retry_target(
                post_id="postId",
                target_id="targetId",
            )


        asyncio.run(main())
        """
        return to_async(super().retry_target)(
            post_id, target_id, request_options=request_options
        )

    def validate(  # type: ignore[override]
        self,
        *,
        parts: List[ValidatePostRequestPartsItemParams],
        targets: List[ValidatePostRequestTargetsItemParams],
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ValidatePostsResponse]:
        """
        Checks text and media against each network's rules without saving anything. `issues` would stop the post from publishing; `warnings` wouldn't.

        Parameters
        ----------
        parts : typing.Sequence[ValidatePostRequestPartsItem]

        targets : typing.Sequence[ValidatePostRequestTargetsItem]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ValidatePostsResponse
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
            await client.posts.validate(
                parts=[
                    {
                        "text": "text"
                    }
                ],
                targets=[
                    {
                        "platform": "linkedin",
                        "target_id": "targetId"
                    }
                ],
            )


        asyncio.run(main())
        """
        return to_async(super().validate)(
            parts=parts, targets=targets, request_options=request_options
        )

    def review(  # type: ignore[override]
        self,
        *,
        input: ReviewPostInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CommandReceipt]:
        """
        Approves a post, or sends it back to draft with a comment.

        Parameters
        ----------
        input : ReviewPostInput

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
            await client.posts.review(
                input={
                    "comment": "comment",
                    "decision": "approved",
                    "post_id": "postId",
                    "reviewer_name": "reviewerName",
                    "workspace_id": "workspaceId"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().review)(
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

    def schedule(  # type: ignore[override]
        self,
        *,
        input: SchedulePostInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CommandReceipt]:
        """
        Sets when a post publishes, in UTC. Use the current time to publish as soon as possible. YouTube posts from an agent or an API key need a person's approval first.

        Parameters
        ----------
        input : SchedulePostInput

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
            await client.posts.schedule(
                command_id="cmd_schedule_post_q4_launch",
                consistency="strong",
                input={
                    "post_id": "post_q4_launch",
                    "scheduled_at": "2026-12-18T15:00:00.000Z",
                    "time_zone": "America/New_York",
                    "workspace_id": "ws_northstar"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().schedule)(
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

    def submit_for_review(  # type: ignore[override]
        self,
        *,
        input: SubmitPostForReviewInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CommandReceipt]:
        """
        Asks an owner or approver to review a draft.

        Parameters
        ----------
        input : SubmitPostForReviewInput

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
            await client.posts.submit_for_review(
                input={
                    "post_id": "postId",
                    "workspace_id": "workspaceId"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().submit_for_review)(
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

    def update(  # type: ignore[override]
        self,
        *,
        input: UpdatePostInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CommandReceipt]:
        """
        Replaces a post's text, media, and targets. A scheduled or approved post goes back to draft.

        Parameters
        ----------
        input : UpdatePostInput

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
            await client.posts.update(
                input={
                    "parts": [
                        {
                            "media_ids": [
                                "mediaIds"
                            ],
                            "text": "text"
                        }
                    ],
                    "post_id": "postId",
                    "targets": [
                        {
                            "platform": "linkedin",
                            "social_account_id": "socialAccountId",
                            "target_id": "targetId"
                        }
                    ],
                    "workspace_id": "workspaceId"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().update)(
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
    ) -> Awaitable[GetPostsResponse]:
        """
        Returns every post in the workspace with its status and targets.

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
        GetPostsResponse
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
            await client.posts.get(
                key="key",
                stream="stream",
                version=3,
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
    ) -> AsyncStream[WatchPostsResponse]:
        """
        Sends the current posts, then again whenever one changes status.

        Parameters
        ----------
        key : str
            Your workspace's ID, such as `ws_northstar`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncStream[WatchPostsResponse]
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
            async for chunk in client.posts.watch(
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


class AsyncRawPostsClient:
    """
    Async raw-response client for AsyncPostsClient.
    """

    def __init__(self, client: AsyncPostsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def cancel(
        self,
        *,
        input: CancelPostInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = await AsyncPostsClient.cancel(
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

    async def create(
        self,
        *,
        input: CreatePostInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CreatePostResponse]:
        data = await AsyncPostsClient.create(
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

    async def retry_target(
        self,
        post_id: str,
        target_id: str,
        *,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[RetryTargetPostsResponse]:
        data = await AsyncPostsClient.retry_target(
            self._client, post_id, target_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def validate(
        self,
        *,
        parts: List[ValidatePostRequestPartsItemParams],
        targets: List[ValidatePostRequestTargetsItemParams],
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ValidatePostsResponse]:
        data = await AsyncPostsClient.validate(
            self._client, parts=parts, targets=targets, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def review(
        self,
        *,
        input: ReviewPostInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = await AsyncPostsClient.review(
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

    async def schedule(
        self,
        *,
        input: SchedulePostInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = await AsyncPostsClient.schedule(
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

    async def submit_for_review(
        self,
        *,
        input: SubmitPostForReviewInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = await AsyncPostsClient.submit_for_review(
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

    async def update(
        self,
        *,
        input: UpdatePostInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = await AsyncPostsClient.update(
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
    ) -> HttpResponse[GetPostsResponse]:
        data = await AsyncPostsClient.get(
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
    ) -> HttpResponse[AsyncStream[WatchPostsResponse]]:
        _call_client = self._client._for_one_call()
        data = AsyncPostsClient.watch(
            _call_client, key, request_options=request_options
        )
        return HttpResponse(
            data=data, response_source=lambda: _call_client._last_response
        )
