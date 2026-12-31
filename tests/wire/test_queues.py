import pytest
from .conftest import get_client, verify_request_count

from peal_social import ForbiddenError, ServiceUnavailableError, UnauthorizedError, UnprocessableEntityError
from peal_social.core.jsonable_encoder import jsonable_encoder


def test_queues_configure_slots() -> None:
    """Test configureSlots endpoint with WireMock"""
    test_id = "queues.configure_slots.0"
    client = get_client(test_id)
    client.queues.configure_slots(
        input={
            "slots": [{"day_of_week": 1, "time": {"hour": 1, "minute": 1}}],
            "time_zone": "timeZone",
            "workspace_id": "workspaceId",
        },
    )
    verify_request_count(test_id, "POST", "/v1/ConfigureQueueSlots", None, 1)


def test_queues_configure_slots_throws_unauthorized_error() -> None:
    """Test configureSlots endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "queues.configure_slots.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.queues.configure_slots(
            input={
                "slots": [
                    {"day_of_week": 6, "time": {"hour": 23, "minute": 59}},
                    {"day_of_week": 6, "time": {"hour": 23, "minute": 59}},
                ],
                "time_zone": "timeZone",
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ConfigureQueueSlots", None, 1)


def test_queues_configure_slots_throws_forbidden_error() -> None:
    """Test configureSlots endpoint error response (ForbiddenError) with WireMock"""
    test_id = "queues.configure_slots.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.queues.configure_slots(
            input={
                "slots": [
                    {"day_of_week": 6, "time": {"hour": 23, "minute": 59}},
                    {"day_of_week": 6, "time": {"hour": 23, "minute": 59}},
                ],
                "time_zone": "timeZone",
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ConfigureQueueSlots", None, 1)


def test_queues_configure_slots_throws_unprocessable_entity_error() -> None:
    """Test configureSlots endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "queues.configure_slots.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.queues.configure_slots(
            input={
                "slots": [
                    {"day_of_week": 6, "time": {"hour": 23, "minute": 59}},
                    {"day_of_week": 6, "time": {"hour": 23, "minute": 59}},
                ],
                "time_zone": "timeZone",
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ConfigureQueueSlots", None, 1)


def test_queues_configure_slots_throws_service_unavailable_error() -> None:
    """Test configureSlots endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "queues.configure_slots.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.queues.configure_slots(
            input={
                "slots": [
                    {"day_of_week": 6, "time": {"hour": 23, "minute": 59}},
                    {"day_of_week": 6, "time": {"hour": 23, "minute": 59}},
                ],
                "time_zone": "timeZone",
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ConfigureQueueSlots", None, 1)


def test_queues_get_slots() -> None:
    """Test getSlots endpoint with WireMock"""
    test_id = "queues.get_slots.0"
    client = get_client(test_id)
    client.queues.get_slots(
        key="key",
    )
    verify_request_count(test_id, "GET", "/v1/WorkspaceQueueSlots/key", None, 1)


def test_queues_get_slots_throws_unauthorized_error() -> None:
    """Test getSlots endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "queues.get_slots.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.queues.get_slots(
            key="key",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceQueueSlots/key", None, 1)


def test_queues_get_slots_throws_forbidden_error() -> None:
    """Test getSlots endpoint error response (ForbiddenError) with WireMock"""
    test_id = "queues.get_slots.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.queues.get_slots(
            key="key",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceQueueSlots/key", None, 1)


def test_queues_get_slots_throws_unprocessable_entity_error() -> None:
    """Test getSlots endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "queues.get_slots.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.queues.get_slots(
            key="key",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceQueueSlots/key", None, 1)


def test_queues_get_slots_throws_service_unavailable_error() -> None:
    """Test getSlots endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "queues.get_slots.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.queues.get_slots(
            key="key",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceQueueSlots/key", None, 1)
