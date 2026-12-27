import pytest
from .conftest import get_client, verify_request_count

from peal_social import (
    BadRequestError,
    ConflictError,
    ForbiddenError,
    NotFoundError,
    ServiceUnavailableError,
    UnauthorizedError,
    UnprocessableEntityError,
)
from peal_social.core.jsonable_encoder import jsonable_encoder


def test_posts_cancel() -> None:
    """Test cancel endpoint with WireMock"""
    test_id = "posts.cancel.0"
    client = get_client(test_id)
    client.posts.cancel(
        input={"post_id": "postId", "workspace_id": "workspaceId"},
    )
    verify_request_count(test_id, "POST", "/v1/CancelPost", None, 1)


def test_posts_cancel_throws_unauthorized_error() -> None:
    """Test cancel endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "posts.cancel.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.posts.cancel(
            input={"post_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/CancelPost", None, 1)


def test_posts_cancel_throws_forbidden_error() -> None:
    """Test cancel endpoint error response (ForbiddenError) with WireMock"""
    test_id = "posts.cancel.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.posts.cancel(
            input={"post_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/CancelPost", None, 1)


def test_posts_cancel_throws_unprocessable_entity_error() -> None:
    """Test cancel endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "posts.cancel.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.posts.cancel(
            input={"post_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/CancelPost", None, 1)


def test_posts_cancel_throws_service_unavailable_error() -> None:
    """Test cancel endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "posts.cancel.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.posts.cancel(
            input={"post_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/CancelPost", None, 1)


def test_posts_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "posts.create.0"
    client = get_client(test_id)
    client.posts.create(
        command_id="cmd_create_post_q4_launch",
        consistency="strong",
        input={
            "idempotency_key": "release_2026_12_15",
            "parts": [{"media_ids": ["med_img_03"], "text": "Our winter blend is back."}],
            "post_id": "post_q4_launch",
            "targets": [
                {"platform": "linkedin", "social_account_id": "conn_li_northstar", "target_id": "tgt_li_01"},
                {"platform": "x", "social_account_id": "conn_x_northstar", "target_id": "tgt_x_01"},
                {"platform": "bluesky", "social_account_id": "conn_bsky_northstar", "target_id": "tgt_bsky_01"},
            ],
            "title": "Peal V2 Launch Announcement",
            "workspace_id": "ws_northstar",
        },
    )
    verify_request_count(test_id, "POST", "/v1/CreatePost", None, 1)


def test_posts_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "posts.create.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.posts.create(
            input={
                "idempotency_key": "x",
                "parts": [
                    {"media_ids": ["mediaIds", "mediaIds"], "text": "text"},
                    {"media_ids": ["mediaIds", "mediaIds"], "text": "text"},
                ],
                "post_id": "x",
                "targets": [
                    {"platform": "linkedin", "social_account_id": "x", "target_id": "x"},
                    {"platform": "linkedin", "social_account_id": "x", "target_id": "x"},
                ],
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/CreatePost", None, 1)


def test_posts_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "posts.create.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.posts.create(
            input={
                "idempotency_key": "x",
                "parts": [
                    {"media_ids": ["mediaIds", "mediaIds"], "text": "text"},
                    {"media_ids": ["mediaIds", "mediaIds"], "text": "text"},
                ],
                "post_id": "x",
                "targets": [
                    {"platform": "linkedin", "social_account_id": "x", "target_id": "x"},
                    {"platform": "linkedin", "social_account_id": "x", "target_id": "x"},
                ],
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/CreatePost", None, 1)


def test_posts_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "posts.create.3"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.posts.create(
            input={
                "idempotency_key": "x",
                "parts": [
                    {"media_ids": ["mediaIds", "mediaIds"], "text": "text"},
                    {"media_ids": ["mediaIds", "mediaIds"], "text": "text"},
                ],
                "post_id": "x",
                "targets": [
                    {"platform": "linkedin", "social_account_id": "x", "target_id": "x"},
                    {"platform": "linkedin", "social_account_id": "x", "target_id": "x"},
                ],
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/CreatePost", None, 1)


def test_posts_create_throws_unprocessable_entity_error() -> None:
    """Test create endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "posts.create.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.posts.create(
            input={
                "idempotency_key": "x",
                "parts": [
                    {"media_ids": ["mediaIds", "mediaIds"], "text": "text"},
                    {"media_ids": ["mediaIds", "mediaIds"], "text": "text"},
                ],
                "post_id": "x",
                "targets": [
                    {"platform": "linkedin", "social_account_id": "x", "target_id": "x"},
                    {"platform": "linkedin", "social_account_id": "x", "target_id": "x"},
                ],
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/CreatePost", None, 1)


def test_posts_create_throws_service_unavailable_error() -> None:
    """Test create endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "posts.create.5"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.posts.create(
            input={
                "idempotency_key": "x",
                "parts": [
                    {"media_ids": ["mediaIds", "mediaIds"], "text": "text"},
                    {"media_ids": ["mediaIds", "mediaIds"], "text": "text"},
                ],
                "post_id": "x",
                "targets": [
                    {"platform": "linkedin", "social_account_id": "x", "target_id": "x"},
                    {"platform": "linkedin", "social_account_id": "x", "target_id": "x"},
                ],
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/CreatePost", None, 1)


def test_posts_retry_target() -> None:
    """Test retryTarget endpoint with WireMock"""
    test_id = "posts.retry_target.0"
    client = get_client(test_id)
    client.posts.retry_target(
        post_id="postId",
        target_id="targetId",
    )
    verify_request_count(test_id, "POST", "/v1/posts/postId/targets/targetId/retry", None, 1)


def test_posts_retry_target_throws_bad_request_error() -> None:
    """Test retryTarget endpoint error response (BadRequestError) with WireMock"""
    test_id = "posts.retry_target.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.posts.retry_target(
            post_id="postId",
            target_id="targetId",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/posts/postId/targets/targetId/retry", None, 1)


def test_posts_retry_target_throws_unauthorized_error() -> None:
    """Test retryTarget endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "posts.retry_target.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.posts.retry_target(
            post_id="postId",
            target_id="targetId",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/posts/postId/targets/targetId/retry", None, 1)


def test_posts_retry_target_throws_forbidden_error() -> None:
    """Test retryTarget endpoint error response (ForbiddenError) with WireMock"""
    test_id = "posts.retry_target.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.posts.retry_target(
            post_id="postId",
            target_id="targetId",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/posts/postId/targets/targetId/retry", None, 1)


def test_posts_retry_target_throws_not_found_error() -> None:
    """Test retryTarget endpoint error response (NotFoundError) with WireMock"""
    test_id = "posts.retry_target.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.posts.retry_target(
            post_id="postId",
            target_id="targetId",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiNotFoundError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "POST", "/v1/posts/postId/targets/targetId/retry", None, 1)


def test_posts_retry_target_throws_conflict_error() -> None:
    """Test retryTarget endpoint error response (ConflictError) with WireMock"""
    test_id = "posts.retry_target.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.posts.retry_target(
            post_id="postId",
            target_id="targetId",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/posts/postId/targets/targetId/retry", None, 1)


def test_posts_retry_target_throws_service_unavailable_error() -> None:
    """Test retryTarget endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "posts.retry_target.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.posts.retry_target(
            post_id="postId",
            target_id="targetId",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/posts/postId/targets/targetId/retry", None, 1)


def test_posts_validate() -> None:
    """Test validate endpoint with WireMock"""
    test_id = "posts.validate.0"
    client = get_client(test_id)
    client.posts.validate(
        parts=[{"text": "text"}],
        targets=[{"platform": "linkedin", "target_id": "targetId"}],
    )
    verify_request_count(test_id, "POST", "/v1/posts/validate", None, 1)


def test_posts_validate_throws_bad_request_error() -> None:
    """Test validate endpoint error response (BadRequestError) with WireMock"""
    test_id = "posts.validate.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.posts.validate(
            parts=[{"text": "text"}, {"text": "text"}],
            targets=[{"platform": "linkedin", "target_id": "x"}, {"platform": "linkedin", "target_id": "x"}],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/posts/validate", None, 1)


def test_posts_validate_throws_unauthorized_error() -> None:
    """Test validate endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "posts.validate.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.posts.validate(
            parts=[{"text": "text"}, {"text": "text"}],
            targets=[{"platform": "linkedin", "target_id": "x"}, {"platform": "linkedin", "target_id": "x"}],
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/posts/validate", None, 1)


def test_posts_validate_throws_forbidden_error() -> None:
    """Test validate endpoint error response (ForbiddenError) with WireMock"""
    test_id = "posts.validate.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.posts.validate(
            parts=[{"text": "text"}, {"text": "text"}],
            targets=[{"platform": "linkedin", "target_id": "x"}, {"platform": "linkedin", "target_id": "x"}],
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/posts/validate", None, 1)


def test_posts_validate_throws_not_found_error() -> None:
    """Test validate endpoint error response (NotFoundError) with WireMock"""
    test_id = "posts.validate.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.posts.validate(
            parts=[{"text": "text"}, {"text": "text"}],
            targets=[{"platform": "linkedin", "target_id": "x"}, {"platform": "linkedin", "target_id": "x"}],
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiNotFoundError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "POST", "/v1/posts/validate", None, 1)


def test_posts_validate_throws_conflict_error() -> None:
    """Test validate endpoint error response (ConflictError) with WireMock"""
    test_id = "posts.validate.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.posts.validate(
            parts=[{"text": "text"}, {"text": "text"}],
            targets=[{"platform": "linkedin", "target_id": "x"}, {"platform": "linkedin", "target_id": "x"}],
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/posts/validate", None, 1)


def test_posts_validate_throws_service_unavailable_error() -> None:
    """Test validate endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "posts.validate.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.posts.validate(
            parts=[{"text": "text"}, {"text": "text"}],
            targets=[{"platform": "linkedin", "target_id": "x"}, {"platform": "linkedin", "target_id": "x"}],
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/posts/validate", None, 1)


def test_posts_review() -> None:
    """Test review endpoint with WireMock"""
    test_id = "posts.review.0"
    client = get_client(test_id)
    client.posts.review(
        input={
            "comment": None,
            "decision": "approved",
            "post_id": "postId",
            "reviewer_name": "reviewerName",
            "revision": 1,
            "workspace_id": "workspaceId",
        },
    )
    verify_request_count(test_id, "POST", "/v1/ReviewPost", None, 1)


def test_posts_review_throws_unauthorized_error() -> None:
    """Test review endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "posts.review.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.posts.review(
            input={
                "comment": None,
                "decision": "approved",
                "post_id": "x",
                "reviewer_name": "x",
                "revision": 1,
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ReviewPost", None, 1)


def test_posts_review_throws_forbidden_error() -> None:
    """Test review endpoint error response (ForbiddenError) with WireMock"""
    test_id = "posts.review.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.posts.review(
            input={
                "comment": None,
                "decision": "approved",
                "post_id": "x",
                "reviewer_name": "x",
                "revision": 1,
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ReviewPost", None, 1)


def test_posts_review_throws_conflict_error() -> None:
    """Test review endpoint error response (ConflictError) with WireMock"""
    test_id = "posts.review.3"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.posts.review(
            input={
                "comment": None,
                "decision": "approved",
                "post_id": "x",
                "reviewer_name": "x",
                "revision": 1,
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ReviewPost", None, 1)


def test_posts_review_throws_unprocessable_entity_error() -> None:
    """Test review endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "posts.review.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.posts.review(
            input={
                "comment": None,
                "decision": "approved",
                "post_id": "x",
                "reviewer_name": "x",
                "revision": 1,
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ReviewPost", None, 1)


def test_posts_review_throws_service_unavailable_error() -> None:
    """Test review endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "posts.review.5"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.posts.review(
            input={
                "comment": None,
                "decision": "approved",
                "post_id": "x",
                "reviewer_name": "x",
                "revision": 1,
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ReviewPost", None, 1)


def test_posts_schedule() -> None:
    """Test schedule endpoint with WireMock"""
    test_id = "posts.schedule.0"
    client = get_client(test_id)
    client.posts.schedule(
        command_id="cmd_schedule_post_q4_launch",
        consistency="strong",
        input={
            "post_id": "post_q4_launch",
            "scheduled_at": "2026-12-18T15:00:00.000Z",
            "time_zone": "America/New_York",
            "workspace_id": "ws_northstar",
        },
    )
    verify_request_count(test_id, "POST", "/v1/SchedulePost", None, 1)


def test_posts_schedule_throws_unauthorized_error() -> None:
    """Test schedule endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "posts.schedule.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.posts.schedule(
            input={"post_id": "x", "scheduled_at": "scheduledAt", "time_zone": "timeZone", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/SchedulePost", None, 1)


def test_posts_schedule_throws_forbidden_error() -> None:
    """Test schedule endpoint error response (ForbiddenError) with WireMock"""
    test_id = "posts.schedule.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.posts.schedule(
            input={"post_id": "x", "scheduled_at": "scheduledAt", "time_zone": "timeZone", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/SchedulePost", None, 1)


def test_posts_schedule_throws_conflict_error() -> None:
    """Test schedule endpoint error response (ConflictError) with WireMock"""
    test_id = "posts.schedule.3"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.posts.schedule(
            input={"post_id": "x", "scheduled_at": "scheduledAt", "time_zone": "timeZone", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/SchedulePost", None, 1)


def test_posts_schedule_throws_unprocessable_entity_error() -> None:
    """Test schedule endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "posts.schedule.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.posts.schedule(
            input={"post_id": "x", "scheduled_at": "scheduledAt", "time_zone": "timeZone", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/SchedulePost", None, 1)


def test_posts_schedule_throws_service_unavailable_error() -> None:
    """Test schedule endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "posts.schedule.5"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.posts.schedule(
            input={"post_id": "x", "scheduled_at": "scheduledAt", "time_zone": "timeZone", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/SchedulePost", None, 1)


def test_posts_submit_for_review() -> None:
    """Test submitForReview endpoint with WireMock"""
    test_id = "posts.submit_for_review.0"
    client = get_client(test_id)
    client.posts.submit_for_review(
        input={"post_id": "postId", "workspace_id": "workspaceId"},
    )
    verify_request_count(test_id, "POST", "/v1/SubmitPostForReview", None, 1)


def test_posts_submit_for_review_throws_unauthorized_error() -> None:
    """Test submitForReview endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "posts.submit_for_review.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.posts.submit_for_review(
            input={"post_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/SubmitPostForReview", None, 1)


def test_posts_submit_for_review_throws_forbidden_error() -> None:
    """Test submitForReview endpoint error response (ForbiddenError) with WireMock"""
    test_id = "posts.submit_for_review.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.posts.submit_for_review(
            input={"post_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/SubmitPostForReview", None, 1)


def test_posts_submit_for_review_throws_unprocessable_entity_error() -> None:
    """Test submitForReview endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "posts.submit_for_review.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.posts.submit_for_review(
            input={"post_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/SubmitPostForReview", None, 1)


def test_posts_submit_for_review_throws_service_unavailable_error() -> None:
    """Test submitForReview endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "posts.submit_for_review.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.posts.submit_for_review(
            input={"post_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/SubmitPostForReview", None, 1)


def test_posts_update() -> None:
    """Test update endpoint with WireMock"""
    test_id = "posts.update.0"
    client = get_client(test_id)
    client.posts.update(
        input={
            "parts": [{"media_ids": ["mediaIds"], "text": "text"}],
            "post_id": "postId",
            "targets": [{"platform": "linkedin", "social_account_id": "socialAccountId", "target_id": "targetId"}],
            "workspace_id": "workspaceId",
        },
    )
    verify_request_count(test_id, "POST", "/v1/UpdatePost", None, 1)


def test_posts_update_throws_unauthorized_error() -> None:
    """Test update endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "posts.update.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.posts.update(
            input={
                "parts": [
                    {"media_ids": ["mediaIds", "mediaIds"], "text": "text"},
                    {"media_ids": ["mediaIds", "mediaIds"], "text": "text"},
                ],
                "post_id": "x",
                "targets": [
                    {"platform": "linkedin", "social_account_id": "x", "target_id": "x"},
                    {"platform": "linkedin", "social_account_id": "x", "target_id": "x"},
                ],
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/UpdatePost", None, 1)


def test_posts_update_throws_forbidden_error() -> None:
    """Test update endpoint error response (ForbiddenError) with WireMock"""
    test_id = "posts.update.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.posts.update(
            input={
                "parts": [
                    {"media_ids": ["mediaIds", "mediaIds"], "text": "text"},
                    {"media_ids": ["mediaIds", "mediaIds"], "text": "text"},
                ],
                "post_id": "x",
                "targets": [
                    {"platform": "linkedin", "social_account_id": "x", "target_id": "x"},
                    {"platform": "linkedin", "social_account_id": "x", "target_id": "x"},
                ],
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/UpdatePost", None, 1)


def test_posts_update_throws_conflict_error() -> None:
    """Test update endpoint error response (ConflictError) with WireMock"""
    test_id = "posts.update.3"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.posts.update(
            input={
                "parts": [
                    {"media_ids": ["mediaIds", "mediaIds"], "text": "text"},
                    {"media_ids": ["mediaIds", "mediaIds"], "text": "text"},
                ],
                "post_id": "x",
                "targets": [
                    {"platform": "linkedin", "social_account_id": "x", "target_id": "x"},
                    {"platform": "linkedin", "social_account_id": "x", "target_id": "x"},
                ],
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/UpdatePost", None, 1)


def test_posts_update_throws_unprocessable_entity_error() -> None:
    """Test update endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "posts.update.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.posts.update(
            input={
                "parts": [
                    {"media_ids": ["mediaIds", "mediaIds"], "text": "text"},
                    {"media_ids": ["mediaIds", "mediaIds"], "text": "text"},
                ],
                "post_id": "x",
                "targets": [
                    {"platform": "linkedin", "social_account_id": "x", "target_id": "x"},
                    {"platform": "linkedin", "social_account_id": "x", "target_id": "x"},
                ],
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/UpdatePost", None, 1)


def test_posts_update_throws_service_unavailable_error() -> None:
    """Test update endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "posts.update.5"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.posts.update(
            input={
                "parts": [
                    {"media_ids": ["mediaIds", "mediaIds"], "text": "text"},
                    {"media_ids": ["mediaIds", "mediaIds"], "text": "text"},
                ],
                "post_id": "x",
                "targets": [
                    {"platform": "linkedin", "social_account_id": "x", "target_id": "x"},
                    {"platform": "linkedin", "social_account_id": "x", "target_id": "x"},
                ],
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/UpdatePost", None, 1)


def test_posts_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "posts.get.0"
    client = get_client(test_id)
    client.posts.get(
        key="key",
    )
    verify_request_count(test_id, "GET", "/v1/WorkspacePosts/key", None, 1)


def test_posts_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "posts.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.posts.get(
            key="key",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspacePosts/key", None, 1)


def test_posts_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "posts.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.posts.get(
            key="key",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspacePosts/key", None, 1)


def test_posts_get_throws_unprocessable_entity_error() -> None:
    """Test get endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "posts.get.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.posts.get(
            key="key",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspacePosts/key", None, 1)


def test_posts_get_throws_service_unavailable_error() -> None:
    """Test get endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "posts.get.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.posts.get(
            key="key",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspacePosts/key", None, 1)


def test_posts_watch() -> None:
    """Test watch endpoint with WireMock"""
    test_id = "posts.watch.0"
    client = get_client(test_id)
    for _ in client.posts.watch(
        key="key",
    ):
        pass
    verify_request_count(test_id, "GET", "/v1/WorkspacePosts/key/watch", None, 1)


def test_posts_watch_throws_unauthorized_error() -> None:
    """Test watch endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "posts.watch.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        for _ in client.posts.watch(
            key="key",
        ):
            pass
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspacePosts/key/watch", None, 1)


def test_posts_watch_throws_forbidden_error() -> None:
    """Test watch endpoint error response (ForbiddenError) with WireMock"""
    test_id = "posts.watch.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        for _ in client.posts.watch(
            key="key",
        ):
            pass
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspacePosts/key/watch", None, 1)


def test_posts_watch_throws_service_unavailable_error() -> None:
    """Test watch endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "posts.watch.3"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        for _ in client.posts.watch(
            key="key",
        ):
            pass
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspacePosts/key/watch", None, 1)
