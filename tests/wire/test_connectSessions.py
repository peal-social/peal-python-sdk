import pytest
from .conftest import get_client, verify_request_count

from peal_social import (
    BadRequestError,
    ConflictError,
    ForbiddenError,
    NotFoundError,
    ServiceUnavailableError,
    UnauthorizedError,
)
from peal_social.core.jsonable_encoder import jsonable_encoder


def test_connectSessions_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "connect_sessions.create.0"
    client = get_client(test_id)
    client.connect_sessions.create(
        platform="linkedin",
        profile_id="profileId",
        redirect_url="redirectUrl",
    )
    verify_request_count(test_id, "POST", "/v1/connect-sessions", None, 1)


def test_connectSessions_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "connect_sessions.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.connect_sessions.create(
            platform="linkedin",
            profile_id="x",
            redirect_url="x",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiBadRequestError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "POST", "/v1/connect-sessions", None, 1)


def test_connectSessions_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "connect_sessions.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.connect_sessions.create(
            platform="linkedin",
            profile_id="x",
            redirect_url="x",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/connect-sessions", None, 1)


def test_connectSessions_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "connect_sessions.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.connect_sessions.create(
            platform="linkedin",
            profile_id="x",
            redirect_url="x",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/connect-sessions", None, 1)


def test_connectSessions_create_throws_not_found_error() -> None:
    """Test create endpoint error response (NotFoundError) with WireMock"""
    test_id = "connect_sessions.create.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.connect_sessions.create(
            platform="linkedin",
            profile_id="x",
            redirect_url="x",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiNotFoundError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "POST", "/v1/connect-sessions", None, 1)


def test_connectSessions_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "connect_sessions.create.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.connect_sessions.create(
            platform="linkedin",
            profile_id="x",
            redirect_url="x",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiConflictError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "POST", "/v1/connect-sessions", None, 1)


def test_connectSessions_create_throws_service_unavailable_error() -> None:
    """Test create endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "connect_sessions.create.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.connect_sessions.create(
            platform="linkedin",
            profile_id="x",
            redirect_url="x",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiServiceUnavailableError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "POST", "/v1/connect-sessions", None, 1)


def test_connectSessions_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "connect_sessions.get.0"
    client = get_client(test_id)
    client.connect_sessions.get(
        session_id="sessionId",
    )
    verify_request_count(test_id, "GET", "/v1/connect-sessions/sessionId", None, 1)


def test_connectSessions_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "connect_sessions.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.connect_sessions.get(
            session_id="sessionId",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiBadRequestError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "GET", "/v1/connect-sessions/sessionId", None, 1)


def test_connectSessions_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "connect_sessions.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.connect_sessions.get(
            session_id="sessionId",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/connect-sessions/sessionId", None, 1)


def test_connectSessions_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "connect_sessions.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.connect_sessions.get(
            session_id="sessionId",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/connect-sessions/sessionId", None, 1)


def test_connectSessions_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "connect_sessions.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.connect_sessions.get(
            session_id="sessionId",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiNotFoundError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "GET", "/v1/connect-sessions/sessionId", None, 1)


def test_connectSessions_get_throws_conflict_error() -> None:
    """Test get endpoint error response (ConflictError) with WireMock"""
    test_id = "connect_sessions.get.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.connect_sessions.get(
            session_id="sessionId",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiConflictError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "GET", "/v1/connect-sessions/sessionId", None, 1)


def test_connectSessions_get_throws_service_unavailable_error() -> None:
    """Test get endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "connect_sessions.get.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.connect_sessions.get(
            session_id="sessionId",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiServiceUnavailableError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "GET", "/v1/connect-sessions/sessionId", None, 1)


def test_connectSessions_finalize() -> None:
    """Test finalize endpoint with WireMock"""
    test_id = "connect_sessions.finalize.0"
    client = get_client(test_id)
    client.connect_sessions.finalize(
        session_id="sessionId",
        selected_account_ids=["selectedAccountIds"],
    )
    verify_request_count(test_id, "POST", "/v1/connect-sessions/sessionId/finalize", None, 1)


def test_connectSessions_finalize_throws_bad_request_error() -> None:
    """Test finalize endpoint error response (BadRequestError) with WireMock"""
    test_id = "connect_sessions.finalize.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.connect_sessions.finalize(
            session_id="sessionId",
            selected_account_ids=["selectedAccountIds", "selectedAccountIds"],
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiBadRequestError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "POST", "/v1/connect-sessions/sessionId/finalize", None, 1)


def test_connectSessions_finalize_throws_unauthorized_error() -> None:
    """Test finalize endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "connect_sessions.finalize.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.connect_sessions.finalize(
            session_id="sessionId",
            selected_account_ids=["selectedAccountIds", "selectedAccountIds"],
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/connect-sessions/sessionId/finalize", None, 1)


def test_connectSessions_finalize_throws_forbidden_error() -> None:
    """Test finalize endpoint error response (ForbiddenError) with WireMock"""
    test_id = "connect_sessions.finalize.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.connect_sessions.finalize(
            session_id="sessionId",
            selected_account_ids=["selectedAccountIds", "selectedAccountIds"],
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/connect-sessions/sessionId/finalize", None, 1)


def test_connectSessions_finalize_throws_not_found_error() -> None:
    """Test finalize endpoint error response (NotFoundError) with WireMock"""
    test_id = "connect_sessions.finalize.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.connect_sessions.finalize(
            session_id="sessionId",
            selected_account_ids=["selectedAccountIds", "selectedAccountIds"],
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiNotFoundError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "POST", "/v1/connect-sessions/sessionId/finalize", None, 1)


def test_connectSessions_finalize_throws_conflict_error() -> None:
    """Test finalize endpoint error response (ConflictError) with WireMock"""
    test_id = "connect_sessions.finalize.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.connect_sessions.finalize(
            session_id="sessionId",
            selected_account_ids=["selectedAccountIds", "selectedAccountIds"],
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiConflictError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "POST", "/v1/connect-sessions/sessionId/finalize", None, 1)


def test_connectSessions_finalize_throws_service_unavailable_error() -> None:
    """Test finalize endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "connect_sessions.finalize.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.connect_sessions.finalize(
            session_id="sessionId",
            selected_account_ids=["selectedAccountIds", "selectedAccountIds"],
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiServiceUnavailableError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "POST", "/v1/connect-sessions/sessionId/finalize", None, 1)
