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


def test_profiles_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "profiles.list_.0"
    client = get_client(test_id)
    client.profiles.list()
    verify_request_count(test_id, "GET", "/v1/profiles", None, 1)


def test_profiles_list__throws_bad_request_error() -> None:
    """Test list endpoint error response (BadRequestError) with WireMock"""
    test_id = "profiles.list_.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.profiles.list()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiBadRequestError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "GET", "/v1/profiles", None, 1)


def test_profiles_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "profiles.list_.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.profiles.list()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/profiles", None, 1)


def test_profiles_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "profiles.list_.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.profiles.list()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/profiles", None, 1)


def test_profiles_list__throws_not_found_error() -> None:
    """Test list endpoint error response (NotFoundError) with WireMock"""
    test_id = "profiles.list_.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.profiles.list()
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiNotFoundError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "GET", "/v1/profiles", None, 1)


def test_profiles_list__throws_conflict_error() -> None:
    """Test list endpoint error response (ConflictError) with WireMock"""
    test_id = "profiles.list_.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.profiles.list()
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiConflictError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "GET", "/v1/profiles", None, 1)


def test_profiles_list__throws_service_unavailable_error() -> None:
    """Test list endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "profiles.list_.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.profiles.list()
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiServiceUnavailableError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "GET", "/v1/profiles", None, 1)


def test_profiles_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "profiles.create.0"
    client = get_client(test_id)
    client.profiles.create(
        display_name="displayName",
        external_id="externalId",
    )
    verify_request_count(test_id, "POST", "/v1/profiles", None, 1)


def test_profiles_create_throws_bad_request_error() -> None:
    """Test create endpoint error response (BadRequestError) with WireMock"""
    test_id = "profiles.create.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.profiles.create(
            display_name="x",
            external_id="x",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiBadRequestError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "POST", "/v1/profiles", None, 1)


def test_profiles_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "profiles.create.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.profiles.create(
            display_name="x",
            external_id="x",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/profiles", None, 1)


def test_profiles_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "profiles.create.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.profiles.create(
            display_name="x",
            external_id="x",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/profiles", None, 1)


def test_profiles_create_throws_not_found_error() -> None:
    """Test create endpoint error response (NotFoundError) with WireMock"""
    test_id = "profiles.create.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.profiles.create(
            display_name="x",
            external_id="x",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiNotFoundError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "POST", "/v1/profiles", None, 1)


def test_profiles_create_throws_conflict_error() -> None:
    """Test create endpoint error response (ConflictError) with WireMock"""
    test_id = "profiles.create.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.profiles.create(
            display_name="x",
            external_id="x",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiConflictError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "POST", "/v1/profiles", None, 1)


def test_profiles_create_throws_service_unavailable_error() -> None:
    """Test create endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "profiles.create.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.profiles.create(
            display_name="x",
            external_id="x",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiServiceUnavailableError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "POST", "/v1/profiles", None, 1)


def test_profiles_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "profiles.get.0"
    client = get_client(test_id)
    client.profiles.get(
        profile_id="profileId",
    )
    verify_request_count(test_id, "GET", "/v1/profiles/profileId", None, 1)


def test_profiles_get_throws_bad_request_error() -> None:
    """Test get endpoint error response (BadRequestError) with WireMock"""
    test_id = "profiles.get.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.profiles.get(
            profile_id="profileId",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiBadRequestError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "GET", "/v1/profiles/profileId", None, 1)


def test_profiles_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "profiles.get.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.profiles.get(
            profile_id="profileId",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/profiles/profileId", None, 1)


def test_profiles_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "profiles.get.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.profiles.get(
            profile_id="profileId",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/profiles/profileId", None, 1)


def test_profiles_get_throws_not_found_error() -> None:
    """Test get endpoint error response (NotFoundError) with WireMock"""
    test_id = "profiles.get.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.profiles.get(
            profile_id="profileId",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiNotFoundError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "GET", "/v1/profiles/profileId", None, 1)


def test_profiles_get_throws_conflict_error() -> None:
    """Test get endpoint error response (ConflictError) with WireMock"""
    test_id = "profiles.get.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.profiles.get(
            profile_id="profileId",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiConflictError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "GET", "/v1/profiles/profileId", None, 1)


def test_profiles_get_throws_service_unavailable_error() -> None:
    """Test get endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "profiles.get.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.profiles.get(
            profile_id="profileId",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiServiceUnavailableError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "GET", "/v1/profiles/profileId", None, 1)


def test_profiles_upsert_by_external_id() -> None:
    """Test upsertByExternalId endpoint with WireMock"""
    test_id = "profiles.upsert_by_external_id.0"
    client = get_client(test_id)
    client.profiles.upsert_by_external_id(
        external_id="externalId",
        display_name="displayName",
    )
    verify_request_count(test_id, "PUT", "/v1/profiles/by-external/externalId", None, 1)


def test_profiles_upsert_by_external_id_throws_bad_request_error() -> None:
    """Test upsertByExternalId endpoint error response (BadRequestError) with WireMock"""
    test_id = "profiles.upsert_by_external_id.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.profiles.upsert_by_external_id(
            external_id="externalId",
            display_name="x",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiBadRequestError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "PUT", "/v1/profiles/by-external/externalId", None, 1)


def test_profiles_upsert_by_external_id_throws_unauthorized_error() -> None:
    """Test upsertByExternalId endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "profiles.upsert_by_external_id.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.profiles.upsert_by_external_id(
            external_id="externalId",
            display_name="x",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/v1/profiles/by-external/externalId", None, 1)


def test_profiles_upsert_by_external_id_throws_forbidden_error() -> None:
    """Test upsertByExternalId endpoint error response (ForbiddenError) with WireMock"""
    test_id = "profiles.upsert_by_external_id.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.profiles.upsert_by_external_id(
            external_id="externalId",
            display_name="x",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "PUT", "/v1/profiles/by-external/externalId", None, 1)


def test_profiles_upsert_by_external_id_throws_not_found_error() -> None:
    """Test upsertByExternalId endpoint error response (NotFoundError) with WireMock"""
    test_id = "profiles.upsert_by_external_id.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.profiles.upsert_by_external_id(
            external_id="externalId",
            display_name="x",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiNotFoundError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "PUT", "/v1/profiles/by-external/externalId", None, 1)


def test_profiles_upsert_by_external_id_throws_conflict_error() -> None:
    """Test upsertByExternalId endpoint error response (ConflictError) with WireMock"""
    test_id = "profiles.upsert_by_external_id.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.profiles.upsert_by_external_id(
            external_id="externalId",
            display_name="x",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiConflictError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "PUT", "/v1/profiles/by-external/externalId", None, 1)


def test_profiles_upsert_by_external_id_throws_service_unavailable_error() -> None:
    """Test upsertByExternalId endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "profiles.upsert_by_external_id.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.profiles.upsert_by_external_id(
            external_id="externalId",
            display_name="x",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiServiceUnavailableError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "PUT", "/v1/profiles/by-external/externalId", None, 1)
