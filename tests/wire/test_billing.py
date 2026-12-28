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


def test_billing_cancel_subscription() -> None:
    """Test cancelSubscription endpoint with WireMock"""
    test_id = "billing.cancel_subscription.0"
    client = get_client(test_id)
    client.billing.cancel_subscription(
        input={"cancel_immediately": True, "workspace_id": "workspaceId"},
    )
    verify_request_count(test_id, "POST", "/v1/CancelSubscription", None, 1)


def test_billing_cancel_subscription_throws_unauthorized_error() -> None:
    """Test cancelSubscription endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "billing.cancel_subscription.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.billing.cancel_subscription(
            input={"cancel_immediately": True, "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/CancelSubscription", None, 1)


def test_billing_cancel_subscription_throws_forbidden_error() -> None:
    """Test cancelSubscription endpoint error response (ForbiddenError) with WireMock"""
    test_id = "billing.cancel_subscription.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.billing.cancel_subscription(
            input={"cancel_immediately": True, "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/CancelSubscription", None, 1)


def test_billing_cancel_subscription_throws_unprocessable_entity_error() -> None:
    """Test cancelSubscription endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "billing.cancel_subscription.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.billing.cancel_subscription(
            input={"cancel_immediately": True, "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/CancelSubscription", None, 1)


def test_billing_cancel_subscription_throws_service_unavailable_error() -> None:
    """Test cancelSubscription endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "billing.cancel_subscription.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.billing.cancel_subscription(
            input={"cancel_immediately": True, "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/CancelSubscription", None, 1)


def test_billing_configure_x_guardrail() -> None:
    """Test configureXGuardrail endpoint with WireMock"""
    test_id = "billing.configure_x_guardrail.0"
    client = get_client(test_id)
    client.billing.configure_x_guardrail(
        input={"mode": "includedAllowance", "monthly_cap_cents": 1, "workspace_id": "workspaceId"},
    )
    verify_request_count(test_id, "POST", "/v1/ConfigureXGuardrail", None, 1)


def test_billing_configure_x_guardrail_throws_unauthorized_error() -> None:
    """Test configureXGuardrail endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "billing.configure_x_guardrail.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.billing.configure_x_guardrail(
            input={"mode": "includedAllowance", "monthly_cap_cents": 1, "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ConfigureXGuardrail", None, 1)


def test_billing_configure_x_guardrail_throws_forbidden_error() -> None:
    """Test configureXGuardrail endpoint error response (ForbiddenError) with WireMock"""
    test_id = "billing.configure_x_guardrail.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.billing.configure_x_guardrail(
            input={"mode": "includedAllowance", "monthly_cap_cents": 1, "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ConfigureXGuardrail", None, 1)


def test_billing_configure_x_guardrail_throws_unprocessable_entity_error() -> None:
    """Test configureXGuardrail endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "billing.configure_x_guardrail.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.billing.configure_x_guardrail(
            input={"mode": "includedAllowance", "monthly_cap_cents": 1, "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ConfigureXGuardrail", None, 1)


def test_billing_configure_x_guardrail_throws_service_unavailable_error() -> None:
    """Test configureXGuardrail endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "billing.configure_x_guardrail.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.billing.configure_x_guardrail(
            input={"mode": "includedAllowance", "monthly_cap_cents": 1, "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ConfigureXGuardrail", None, 1)


def test_billing_remove_payment_method() -> None:
    """Test removePaymentMethod endpoint with WireMock"""
    test_id = "billing.remove_payment_method.0"
    client = get_client(test_id)
    client.billing.remove_payment_method(
        input={"workspace_id": "workspaceId"},
    )
    verify_request_count(test_id, "POST", "/v1/RemovePaymentMethod", None, 1)


def test_billing_remove_payment_method_throws_unauthorized_error() -> None:
    """Test removePaymentMethod endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "billing.remove_payment_method.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.billing.remove_payment_method(
            input={"workspace_id": "x"},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RemovePaymentMethod", None, 1)


def test_billing_remove_payment_method_throws_forbidden_error() -> None:
    """Test removePaymentMethod endpoint error response (ForbiddenError) with WireMock"""
    test_id = "billing.remove_payment_method.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.billing.remove_payment_method(
            input={"workspace_id": "x"},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RemovePaymentMethod", None, 1)


def test_billing_remove_payment_method_throws_unprocessable_entity_error() -> None:
    """Test removePaymentMethod endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "billing.remove_payment_method.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.billing.remove_payment_method(
            input={"workspace_id": "x"},
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RemovePaymentMethod", None, 1)


def test_billing_remove_payment_method_throws_service_unavailable_error() -> None:
    """Test removePaymentMethod endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "billing.remove_payment_method.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.billing.remove_payment_method(
            input={"workspace_id": "x"},
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RemovePaymentMethod", None, 1)


def test_billing_get_usage() -> None:
    """Test getUsage endpoint with WireMock"""
    test_id = "billing.get_usage.0"
    client = get_client(test_id)
    client.billing.get_usage()
    verify_request_count(test_id, "GET", "/v1/usage", None, 1)


def test_billing_get_usage_throws_bad_request_error() -> None:
    """Test getUsage endpoint error response (BadRequestError) with WireMock"""
    test_id = "billing.get_usage.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.billing.get_usage()
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/usage", None, 1)


def test_billing_get_usage_throws_unauthorized_error() -> None:
    """Test getUsage endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "billing.get_usage.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.billing.get_usage()
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/usage", None, 1)


def test_billing_get_usage_throws_forbidden_error() -> None:
    """Test getUsage endpoint error response (ForbiddenError) with WireMock"""
    test_id = "billing.get_usage.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.billing.get_usage()
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/usage", None, 1)


def test_billing_get_usage_throws_not_found_error() -> None:
    """Test getUsage endpoint error response (NotFoundError) with WireMock"""
    test_id = "billing.get_usage.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.billing.get_usage()
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiNotFoundError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "GET", "/v1/usage", None, 1)


def test_billing_get_usage_throws_conflict_error() -> None:
    """Test getUsage endpoint error response (ConflictError) with WireMock"""
    test_id = "billing.get_usage.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.billing.get_usage()
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/usage", None, 1)


def test_billing_get_usage_throws_service_unavailable_error() -> None:
    """Test getUsage endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "billing.get_usage.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.billing.get_usage()
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/usage", None, 1)


def test_billing_get_entitlements() -> None:
    """Test getEntitlements endpoint with WireMock"""
    test_id = "billing.get_entitlements.0"
    client = get_client(test_id)
    client.billing.get_entitlements(
        key="key",
    )
    verify_request_count(test_id, "GET", "/v1/WorkspaceEntitlements/key", None, 1)


def test_billing_get_entitlements_throws_unauthorized_error() -> None:
    """Test getEntitlements endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "billing.get_entitlements.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.billing.get_entitlements(
            key="key",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceEntitlements/key", None, 1)


def test_billing_get_entitlements_throws_forbidden_error() -> None:
    """Test getEntitlements endpoint error response (ForbiddenError) with WireMock"""
    test_id = "billing.get_entitlements.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.billing.get_entitlements(
            key="key",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceEntitlements/key", None, 1)


def test_billing_get_entitlements_throws_unprocessable_entity_error() -> None:
    """Test getEntitlements endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "billing.get_entitlements.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.billing.get_entitlements(
            key="key",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceEntitlements/key", None, 1)


def test_billing_get_entitlements_throws_service_unavailable_error() -> None:
    """Test getEntitlements endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "billing.get_entitlements.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.billing.get_entitlements(
            key="key",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceEntitlements/key", None, 1)
