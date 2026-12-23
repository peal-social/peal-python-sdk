import pytest
from .conftest import get_client, verify_request_count

from peal_social import ForbiddenError, UnauthorizedError, UnprocessableEntityError
from peal_social.core.jsonable_encoder import jsonable_encoder


def test_reviews_create_batch() -> None:
    """Test createBatch endpoint with WireMock"""
    test_id = "reviews.create_batch.0"
    client = get_client(test_id)
    client.reviews.create_batch(
        command_id="cmd_review_batch_wk51",
        input={
            "expires_at": "2026-12-22T23:59:59.000Z",
            "post_ids": ["post_q4_launch"],
            "review_batch_id": "rev_wk51_northstar",
            "title": "Week of Dec 15–21",
            "token_digest": "sha256_demo_review_wk51",
            "workspace_id": "ws_northstar",
        },
    )
    verify_request_count(test_id, "POST", "/v1/CreateReviewBatch", None, 1)


def test_reviews_create_batch_throws_unauthorized_error() -> None:
    """Test createBatch endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "reviews.create_batch.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.reviews.create_batch(
            input={
                "expires_at": "expiresAt",
                "post_ids": ["postIds", "postIds"],
                "review_batch_id": "x",
                "title": "x",
                "token_digest": "x",
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/CreateReviewBatch", None, 1)


def test_reviews_create_batch_throws_forbidden_error() -> None:
    """Test createBatch endpoint error response (ForbiddenError) with WireMock"""
    test_id = "reviews.create_batch.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.reviews.create_batch(
            input={
                "expires_at": "expiresAt",
                "post_ids": ["postIds", "postIds"],
                "review_batch_id": "x",
                "title": "x",
                "token_digest": "x",
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/CreateReviewBatch", None, 1)


def test_reviews_create_batch_throws_unprocessable_entity_error() -> None:
    """Test createBatch endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "reviews.create_batch.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.reviews.create_batch(
            input={
                "expires_at": "expiresAt",
                "post_ids": ["postIds", "postIds"],
                "review_batch_id": "x",
                "title": "x",
                "token_digest": "x",
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/CreateReviewBatch", None, 1)


def test_reviews_record_decision() -> None:
    """Test recordDecision endpoint with WireMock"""
    test_id = "reviews.record_decision.0"
    client = get_client(test_id)
    client.reviews.record_decision(
        input={
            "comment": None,
            "decision": "approved",
            "post_id": "postId",
            "review_batch_id": "reviewBatchId",
            "reviewer_name": "reviewerName",
            "token_digest": None,
        },
    )
    verify_request_count(test_id, "POST", "/v1/RecordReviewDecision", None, 1)


def test_reviews_record_decision_throws_unauthorized_error() -> None:
    """Test recordDecision endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "reviews.record_decision.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.reviews.record_decision(
            input={
                "comment": None,
                "decision": "approved",
                "post_id": "x",
                "review_batch_id": "x",
                "reviewer_name": "x",
                "token_digest": None,
            },
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RecordReviewDecision", None, 1)


def test_reviews_record_decision_throws_forbidden_error() -> None:
    """Test recordDecision endpoint error response (ForbiddenError) with WireMock"""
    test_id = "reviews.record_decision.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.reviews.record_decision(
            input={
                "comment": None,
                "decision": "approved",
                "post_id": "x",
                "review_batch_id": "x",
                "reviewer_name": "x",
                "token_digest": None,
            },
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RecordReviewDecision", None, 1)


def test_reviews_record_decision_throws_unprocessable_entity_error() -> None:
    """Test recordDecision endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "reviews.record_decision.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.reviews.record_decision(
            input={
                "comment": None,
                "decision": "approved",
                "post_id": "x",
                "review_batch_id": "x",
                "reviewer_name": "x",
                "token_digest": None,
            },
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RecordReviewDecision", None, 1)


def test_reviews_revoke_batch() -> None:
    """Test revokeBatch endpoint with WireMock"""
    test_id = "reviews.revoke_batch.0"
    client = get_client(test_id)
    client.reviews.revoke_batch(
        input={"review_batch_id": "reviewBatchId", "workspace_id": "workspaceId"},
    )
    verify_request_count(test_id, "POST", "/v1/RevokeReviewBatch", None, 1)


def test_reviews_revoke_batch_throws_unauthorized_error() -> None:
    """Test revokeBatch endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "reviews.revoke_batch.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.reviews.revoke_batch(
            input={"review_batch_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RevokeReviewBatch", None, 1)


def test_reviews_revoke_batch_throws_forbidden_error() -> None:
    """Test revokeBatch endpoint error response (ForbiddenError) with WireMock"""
    test_id = "reviews.revoke_batch.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.reviews.revoke_batch(
            input={"review_batch_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RevokeReviewBatch", None, 1)


def test_reviews_revoke_batch_throws_unprocessable_entity_error() -> None:
    """Test revokeBatch endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "reviews.revoke_batch.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.reviews.revoke_batch(
            input={"review_batch_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RevokeReviewBatch", None, 1)


def test_reviews_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "reviews.get.0"
    client = get_client(test_id)
    client.reviews.get(
        key="key",
    )
    verify_request_count(test_id, "GET", "/v1/WorkspaceReviews/key", None, 1)


def test_reviews_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "reviews.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.reviews.get(
            key="key",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceReviews/key", None, 1)


def test_reviews_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "reviews.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.reviews.get(
            key="key",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceReviews/key", None, 1)


def test_reviews_get_throws_unprocessable_entity_error() -> None:
    """Test get endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "reviews.get.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.reviews.get(
            key="key",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceReviews/key", None, 1)
