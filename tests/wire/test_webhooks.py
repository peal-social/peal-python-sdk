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


def test_webhooks_register() -> None:
    """Test register endpoint with WireMock"""
    test_id = "webhooks.register.0"
    client = get_client(test_id)
    client.webhooks.register(
        command_id="cmd_register_hook_01",
        input={
            "endpoint_id": "wh_northstar_ops",
            "events": [
                "post.published",
                "post.failed",
                "social_account.reconnect_required",
                "ad_change.proposed",
                "ad_change.updated",
            ],
            "secret": "whsec_northstar_demo_signing_key",
            "url": "https://hooks.northstar.example/peal",
            "workspace_id": "ws_northstar",
        },
    )
    verify_request_count(test_id, "POST", "/v1/RegisterWebhookEndpoint", None, 1)


def test_webhooks_register_throws_unauthorized_error() -> None:
    """Test register endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "webhooks.register.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.webhooks.register(
            input={
                "endpoint_id": "x",
                "events": ["post.scheduled", "post.scheduled"],
                "secret": "x",
                "url": "url",
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RegisterWebhookEndpoint", None, 1)


def test_webhooks_register_throws_forbidden_error() -> None:
    """Test register endpoint error response (ForbiddenError) with WireMock"""
    test_id = "webhooks.register.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.webhooks.register(
            input={
                "endpoint_id": "x",
                "events": ["post.scheduled", "post.scheduled"],
                "secret": "x",
                "url": "url",
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RegisterWebhookEndpoint", None, 1)


def test_webhooks_register_throws_conflict_error() -> None:
    """Test register endpoint error response (ConflictError) with WireMock"""
    test_id = "webhooks.register.3"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.webhooks.register(
            input={
                "endpoint_id": "x",
                "events": ["post.scheduled", "post.scheduled"],
                "secret": "x",
                "url": "url",
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RegisterWebhookEndpoint", None, 1)


def test_webhooks_register_throws_unprocessable_entity_error() -> None:
    """Test register endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "webhooks.register.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.webhooks.register(
            input={
                "endpoint_id": "x",
                "events": ["post.scheduled", "post.scheduled"],
                "secret": "x",
                "url": "url",
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RegisterWebhookEndpoint", None, 1)


def test_webhooks_register_throws_service_unavailable_error() -> None:
    """Test register endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "webhooks.register.5"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.webhooks.register(
            input={
                "endpoint_id": "x",
                "events": ["post.scheduled", "post.scheduled"],
                "secret": "x",
                "url": "url",
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RegisterWebhookEndpoint", None, 1)


def test_webhooks_revoke() -> None:
    """Test revoke endpoint with WireMock"""
    test_id = "webhooks.revoke.0"
    client = get_client(test_id)
    client.webhooks.revoke(
        input={"endpoint_id": "endpointId", "workspace_id": "workspaceId"},
    )
    verify_request_count(test_id, "POST", "/v1/RevokeWebhookEndpoint", None, 1)


def test_webhooks_revoke_throws_unauthorized_error() -> None:
    """Test revoke endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "webhooks.revoke.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.webhooks.revoke(
            input={"endpoint_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RevokeWebhookEndpoint", None, 1)


def test_webhooks_revoke_throws_forbidden_error() -> None:
    """Test revoke endpoint error response (ForbiddenError) with WireMock"""
    test_id = "webhooks.revoke.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.webhooks.revoke(
            input={"endpoint_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RevokeWebhookEndpoint", None, 1)


def test_webhooks_revoke_throws_unprocessable_entity_error() -> None:
    """Test revoke endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "webhooks.revoke.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.webhooks.revoke(
            input={"endpoint_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RevokeWebhookEndpoint", None, 1)


def test_webhooks_revoke_throws_service_unavailable_error() -> None:
    """Test revoke endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "webhooks.revoke.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.webhooks.revoke(
            input={"endpoint_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RevokeWebhookEndpoint", None, 1)


def test_webhooks_replay_delivery() -> None:
    """Test replayDelivery endpoint with WireMock"""
    test_id = "webhooks.replay_delivery.0"
    client = get_client(test_id)
    client.webhooks.replay_delivery(
        endpoint_id="endpointId",
        delivery_id="deliveryId",
    )
    verify_request_count(test_id, "POST", "/v1/webhooks/endpoints/endpointId/deliveries/deliveryId/replay", None, 1)


def test_webhooks_replay_delivery_throws_bad_request_error() -> None:
    """Test replayDelivery endpoint error response (BadRequestError) with WireMock"""
    test_id = "webhooks.replay_delivery.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.webhooks.replay_delivery(
            endpoint_id="endpointId",
            delivery_id="deliveryId",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/webhooks/endpoints/endpointId/deliveries/deliveryId/replay", None, 1)


def test_webhooks_replay_delivery_throws_unauthorized_error() -> None:
    """Test replayDelivery endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "webhooks.replay_delivery.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.webhooks.replay_delivery(
            endpoint_id="endpointId",
            delivery_id="deliveryId",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/webhooks/endpoints/endpointId/deliveries/deliveryId/replay", None, 1)


def test_webhooks_replay_delivery_throws_forbidden_error() -> None:
    """Test replayDelivery endpoint error response (ForbiddenError) with WireMock"""
    test_id = "webhooks.replay_delivery.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.webhooks.replay_delivery(
            endpoint_id="endpointId",
            delivery_id="deliveryId",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/webhooks/endpoints/endpointId/deliveries/deliveryId/replay", None, 1)


def test_webhooks_replay_delivery_throws_not_found_error() -> None:
    """Test replayDelivery endpoint error response (NotFoundError) with WireMock"""
    test_id = "webhooks.replay_delivery.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.webhooks.replay_delivery(
            endpoint_id="endpointId",
            delivery_id="deliveryId",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiNotFoundError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "POST", "/v1/webhooks/endpoints/endpointId/deliveries/deliveryId/replay", None, 1)


def test_webhooks_replay_delivery_throws_conflict_error() -> None:
    """Test replayDelivery endpoint error response (ConflictError) with WireMock"""
    test_id = "webhooks.replay_delivery.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.webhooks.replay_delivery(
            endpoint_id="endpointId",
            delivery_id="deliveryId",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/webhooks/endpoints/endpointId/deliveries/deliveryId/replay", None, 1)


def test_webhooks_replay_delivery_throws_service_unavailable_error() -> None:
    """Test replayDelivery endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "webhooks.replay_delivery.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.webhooks.replay_delivery(
            endpoint_id="endpointId",
            delivery_id="deliveryId",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/webhooks/endpoints/endpointId/deliveries/deliveryId/replay", None, 1)


def test_webhooks_send_test() -> None:
    """Test sendTest endpoint with WireMock"""
    test_id = "webhooks.send_test.0"
    client = get_client(test_id)
    client.webhooks.send_test(
        endpoint_id="endpointId",
    )
    verify_request_count(test_id, "POST", "/v1/webhooks/endpoints/endpointId/test", None, 1)


def test_webhooks_send_test_throws_bad_request_error() -> None:
    """Test sendTest endpoint error response (BadRequestError) with WireMock"""
    test_id = "webhooks.send_test.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.webhooks.send_test(
            endpoint_id="endpointId",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/webhooks/endpoints/endpointId/test", None, 1)


def test_webhooks_send_test_throws_unauthorized_error() -> None:
    """Test sendTest endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "webhooks.send_test.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.webhooks.send_test(
            endpoint_id="endpointId",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/webhooks/endpoints/endpointId/test", None, 1)


def test_webhooks_send_test_throws_forbidden_error() -> None:
    """Test sendTest endpoint error response (ForbiddenError) with WireMock"""
    test_id = "webhooks.send_test.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.webhooks.send_test(
            endpoint_id="endpointId",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/webhooks/endpoints/endpointId/test", None, 1)


def test_webhooks_send_test_throws_not_found_error() -> None:
    """Test sendTest endpoint error response (NotFoundError) with WireMock"""
    test_id = "webhooks.send_test.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.webhooks.send_test(
            endpoint_id="endpointId",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiNotFoundError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "POST", "/v1/webhooks/endpoints/endpointId/test", None, 1)


def test_webhooks_send_test_throws_conflict_error() -> None:
    """Test sendTest endpoint error response (ConflictError) with WireMock"""
    test_id = "webhooks.send_test.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.webhooks.send_test(
            endpoint_id="endpointId",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/webhooks/endpoints/endpointId/test", None, 1)


def test_webhooks_send_test_throws_service_unavailable_error() -> None:
    """Test sendTest endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "webhooks.send_test.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.webhooks.send_test(
            endpoint_id="endpointId",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/webhooks/endpoints/endpointId/test", None, 1)


def test_webhooks_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "webhooks.list_.0"
    client = get_client(test_id)
    client.webhooks.list(
        key="key",
    )
    verify_request_count(test_id, "GET", "/v1/WorkspaceWebhooks/key", None, 1)


def test_webhooks_list__throws_unauthorized_error() -> None:
    """Test list endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "webhooks.list_.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.webhooks.list(
            key="key",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceWebhooks/key", None, 1)


def test_webhooks_list__throws_forbidden_error() -> None:
    """Test list endpoint error response (ForbiddenError) with WireMock"""
    test_id = "webhooks.list_.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.webhooks.list(
            key="key",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceWebhooks/key", None, 1)


def test_webhooks_list__throws_unprocessable_entity_error() -> None:
    """Test list endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "webhooks.list_.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.webhooks.list(
            key="key",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceWebhooks/key", None, 1)


def test_webhooks_list__throws_service_unavailable_error() -> None:
    """Test list endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "webhooks.list_.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.webhooks.list(
            key="key",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceWebhooks/key", None, 1)
