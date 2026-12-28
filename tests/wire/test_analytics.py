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


def test_analytics_list_account_metrics() -> None:
    """Test listAccountMetrics endpoint with WireMock"""
    test_id = "analytics.list_account_metrics.0"
    client = get_client(test_id)
    client.analytics.list_account_metrics()
    verify_request_count(test_id, "GET", "/v1/analytics/accounts", None, 1)


def test_analytics_list_account_metrics_throws_bad_request_error() -> None:
    """Test listAccountMetrics endpoint error response (BadRequestError) with WireMock"""
    test_id = "analytics.list_account_metrics.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.analytics.list_account_metrics()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/analytics/accounts", None, 1)


def test_analytics_list_account_metrics_throws_unauthorized_error() -> None:
    """Test listAccountMetrics endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "analytics.list_account_metrics.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.analytics.list_account_metrics()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/analytics/accounts", None, 1)


def test_analytics_list_account_metrics_throws_forbidden_error() -> None:
    """Test listAccountMetrics endpoint error response (ForbiddenError) with WireMock"""
    test_id = "analytics.list_account_metrics.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.analytics.list_account_metrics()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/analytics/accounts", None, 1)


def test_analytics_list_account_metrics_throws_not_found_error() -> None:
    """Test listAccountMetrics endpoint error response (NotFoundError) with WireMock"""
    test_id = "analytics.list_account_metrics.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.analytics.list_account_metrics()
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiNotFoundError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "GET", "/v1/analytics/accounts", None, 1)


def test_analytics_list_account_metrics_throws_conflict_error() -> None:
    """Test listAccountMetrics endpoint error response (ConflictError) with WireMock"""
    test_id = "analytics.list_account_metrics.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.analytics.list_account_metrics()
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/analytics/accounts", None, 1)


def test_analytics_list_account_metrics_throws_service_unavailable_error() -> None:
    """Test listAccountMetrics endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "analytics.list_account_metrics.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.analytics.list_account_metrics()
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/analytics/accounts", None, 1)


def test_analytics_list_paid_ad_metrics() -> None:
    """Test listPaidAdMetrics endpoint with WireMock"""
    test_id = "analytics.list_paid_ad_metrics.0"
    client = get_client(test_id)
    client.analytics.list_paid_ad_metrics()
    verify_request_count(test_id, "GET", "/v1/analytics/ads", None, 1)


def test_analytics_list_paid_ad_metrics_throws_bad_request_error() -> None:
    """Test listPaidAdMetrics endpoint error response (BadRequestError) with WireMock"""
    test_id = "analytics.list_paid_ad_metrics.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.analytics.list_paid_ad_metrics()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/analytics/ads", None, 1)


def test_analytics_list_paid_ad_metrics_throws_unauthorized_error() -> None:
    """Test listPaidAdMetrics endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "analytics.list_paid_ad_metrics.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.analytics.list_paid_ad_metrics()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/analytics/ads", None, 1)


def test_analytics_list_paid_ad_metrics_throws_forbidden_error() -> None:
    """Test listPaidAdMetrics endpoint error response (ForbiddenError) with WireMock"""
    test_id = "analytics.list_paid_ad_metrics.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.analytics.list_paid_ad_metrics()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/analytics/ads", None, 1)


def test_analytics_list_paid_ad_metrics_throws_not_found_error() -> None:
    """Test listPaidAdMetrics endpoint error response (NotFoundError) with WireMock"""
    test_id = "analytics.list_paid_ad_metrics.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.analytics.list_paid_ad_metrics()
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiNotFoundError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "GET", "/v1/analytics/ads", None, 1)


def test_analytics_list_paid_ad_metrics_throws_conflict_error() -> None:
    """Test listPaidAdMetrics endpoint error response (ConflictError) with WireMock"""
    test_id = "analytics.list_paid_ad_metrics.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.analytics.list_paid_ad_metrics()
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/analytics/ads", None, 1)


def test_analytics_list_paid_ad_metrics_throws_service_unavailable_error() -> None:
    """Test listPaidAdMetrics endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "analytics.list_paid_ad_metrics.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.analytics.list_paid_ad_metrics()
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/analytics/ads", None, 1)


def test_analytics_get_delta() -> None:
    """Test getDelta endpoint with WireMock"""
    test_id = "analytics.get_delta.0"
    client = get_client(test_id)
    client.analytics.get_delta()
    verify_request_count(test_id, "GET", "/v1/analytics/delta", None, 1)


def test_analytics_get_delta_throws_bad_request_error() -> None:
    """Test getDelta endpoint error response (BadRequestError) with WireMock"""
    test_id = "analytics.get_delta.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.analytics.get_delta()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/analytics/delta", None, 1)


def test_analytics_get_delta_throws_unauthorized_error() -> None:
    """Test getDelta endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "analytics.get_delta.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.analytics.get_delta()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/analytics/delta", None, 1)


def test_analytics_get_delta_throws_forbidden_error() -> None:
    """Test getDelta endpoint error response (ForbiddenError) with WireMock"""
    test_id = "analytics.get_delta.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.analytics.get_delta()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/analytics/delta", None, 1)


def test_analytics_get_delta_throws_not_found_error() -> None:
    """Test getDelta endpoint error response (NotFoundError) with WireMock"""
    test_id = "analytics.get_delta.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.analytics.get_delta()
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiNotFoundError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "GET", "/v1/analytics/delta", None, 1)


def test_analytics_get_delta_throws_conflict_error() -> None:
    """Test getDelta endpoint error response (ConflictError) with WireMock"""
    test_id = "analytics.get_delta.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.analytics.get_delta()
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/analytics/delta", None, 1)


def test_analytics_get_delta_throws_service_unavailable_error() -> None:
    """Test getDelta endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "analytics.get_delta.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.analytics.get_delta()
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/analytics/delta", None, 1)


def test_analytics_list_post_metrics() -> None:
    """Test listPostMetrics endpoint with WireMock"""
    test_id = "analytics.list_post_metrics.0"
    client = get_client(test_id)
    client.analytics.list_post_metrics()
    verify_request_count(test_id, "GET", "/v1/analytics/posts", None, 1)


def test_analytics_list_post_metrics_throws_bad_request_error() -> None:
    """Test listPostMetrics endpoint error response (BadRequestError) with WireMock"""
    test_id = "analytics.list_post_metrics.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.analytics.list_post_metrics()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/analytics/posts", None, 1)


def test_analytics_list_post_metrics_throws_unauthorized_error() -> None:
    """Test listPostMetrics endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "analytics.list_post_metrics.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.analytics.list_post_metrics()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/analytics/posts", None, 1)


def test_analytics_list_post_metrics_throws_forbidden_error() -> None:
    """Test listPostMetrics endpoint error response (ForbiddenError) with WireMock"""
    test_id = "analytics.list_post_metrics.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.analytics.list_post_metrics()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/analytics/posts", None, 1)


def test_analytics_list_post_metrics_throws_not_found_error() -> None:
    """Test listPostMetrics endpoint error response (NotFoundError) with WireMock"""
    test_id = "analytics.list_post_metrics.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.analytics.list_post_metrics()
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiNotFoundError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "GET", "/v1/analytics/posts", None, 1)


def test_analytics_list_post_metrics_throws_conflict_error() -> None:
    """Test listPostMetrics endpoint error response (ConflictError) with WireMock"""
    test_id = "analytics.list_post_metrics.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.analytics.list_post_metrics()
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/analytics/posts", None, 1)


def test_analytics_list_post_metrics_throws_service_unavailable_error() -> None:
    """Test listPostMetrics endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "analytics.list_post_metrics.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.analytics.list_post_metrics()
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/analytics/posts", None, 1)


def test_analytics_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "analytics.get.0"
    client = get_client(test_id)
    client.analytics.get(
        key="key",
    )
    verify_request_count(test_id, "GET", "/v1/WorkspaceAnalytics/key", None, 1)


def test_analytics_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "analytics.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.analytics.get(
            key="key",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceAnalytics/key", None, 1)


def test_analytics_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "analytics.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.analytics.get(
            key="key",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceAnalytics/key", None, 1)


def test_analytics_get_throws_unprocessable_entity_error() -> None:
    """Test get endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "analytics.get.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.analytics.get(
            key="key",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceAnalytics/key", None, 1)


def test_analytics_get_throws_service_unavailable_error() -> None:
    """Test get endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "analytics.get.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.analytics.get(
            key="key",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceAnalytics/key", None, 1)


def test_analytics_get_organic() -> None:
    """Test getOrganic endpoint with WireMock"""
    test_id = "analytics.get_organic.0"
    client = get_client(test_id)
    client.analytics.get_organic(
        key="key",
    )
    verify_request_count(test_id, "GET", "/v1/WorkspaceOrganicAnalytics/key", None, 1)


def test_analytics_get_organic_throws_unauthorized_error() -> None:
    """Test getOrganic endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "analytics.get_organic.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.analytics.get_organic(
            key="key",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceOrganicAnalytics/key", None, 1)


def test_analytics_get_organic_throws_forbidden_error() -> None:
    """Test getOrganic endpoint error response (ForbiddenError) with WireMock"""
    test_id = "analytics.get_organic.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.analytics.get_organic(
            key="key",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceOrganicAnalytics/key", None, 1)


def test_analytics_get_organic_throws_unprocessable_entity_error() -> None:
    """Test getOrganic endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "analytics.get_organic.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.analytics.get_organic(
            key="key",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceOrganicAnalytics/key", None, 1)


def test_analytics_get_organic_throws_service_unavailable_error() -> None:
    """Test getOrganic endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "analytics.get_organic.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.analytics.get_organic(
            key="key",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceOrganicAnalytics/key", None, 1)
