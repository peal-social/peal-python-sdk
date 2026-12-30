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


def test_connections_connect_bluesky_app_password() -> None:
    """Test connectBlueskyAppPassword endpoint with WireMock"""
    test_id = "connections.connect_bluesky_app_password.0"
    client = get_client(test_id)
    client.connections.connect_bluesky_app_password(
        app_password="appPassword",
        identifier="identifier",
    )
    verify_request_count(test_id, "POST", "/v1/connections/bluesky/app-password", None, 1)


def test_connections_connect_bluesky_app_password_throws_bad_request_error() -> None:
    """Test connectBlueskyAppPassword endpoint error response (BadRequestError) with WireMock"""
    test_id = "connections.connect_bluesky_app_password.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.connections.connect_bluesky_app_password(
            app_password="x",
            identifier="x",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/connections/bluesky/app-password", None, 1)


def test_connections_connect_bluesky_app_password_throws_unauthorized_error() -> None:
    """Test connectBlueskyAppPassword endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "connections.connect_bluesky_app_password.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.connections.connect_bluesky_app_password(
            app_password="x",
            identifier="x",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/connections/bluesky/app-password", None, 1)


def test_connections_connect_bluesky_app_password_throws_forbidden_error() -> None:
    """Test connectBlueskyAppPassword endpoint error response (ForbiddenError) with WireMock"""
    test_id = "connections.connect_bluesky_app_password.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.connections.connect_bluesky_app_password(
            app_password="x",
            identifier="x",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/connections/bluesky/app-password", None, 1)


def test_connections_connect_bluesky_app_password_throws_not_found_error() -> None:
    """Test connectBlueskyAppPassword endpoint error response (NotFoundError) with WireMock"""
    test_id = "connections.connect_bluesky_app_password.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.connections.connect_bluesky_app_password(
            app_password="x",
            identifier="x",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiNotFoundError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "POST", "/v1/connections/bluesky/app-password", None, 1)


def test_connections_connect_bluesky_app_password_throws_conflict_error() -> None:
    """Test connectBlueskyAppPassword endpoint error response (ConflictError) with WireMock"""
    test_id = "connections.connect_bluesky_app_password.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.connections.connect_bluesky_app_password(
            app_password="x",
            identifier="x",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/connections/bluesky/app-password", None, 1)


def test_connections_connect_bluesky_app_password_throws_service_unavailable_error() -> None:
    """Test connectBlueskyAppPassword endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "connections.connect_bluesky_app_password.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.connections.connect_bluesky_app_password(
            app_password="x",
            identifier="x",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/connections/bluesky/app-password", None, 1)


def test_connections_connect() -> None:
    """Test connect endpoint with WireMock"""
    test_id = "connections.connect.0"
    client = get_client(test_id)
    client.connections.connect(
        input={
            "display_name": "displayName",
            "external_account_id": "externalAccountId",
            "handle": "handle",
            "login_kind": None,
            "platform": "linkedin",
            "social_account_id": "socialAccountId",
            "token_expires_at": None,
            "vault_ref": "vaultRef",
            "workspace_id": "workspaceId",
        },
    )
    verify_request_count(test_id, "POST", "/v1/ConnectSocialAccount", None, 1)


def test_connections_connect_throws_unauthorized_error() -> None:
    """Test connect endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "connections.connect.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.connections.connect(
            input={
                "display_name": "x",
                "external_account_id": "x",
                "handle": "x",
                "login_kind": None,
                "platform": "linkedin",
                "social_account_id": "x",
                "token_expires_at": None,
                "vault_ref": "x",
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ConnectSocialAccount", None, 1)


def test_connections_connect_throws_forbidden_error() -> None:
    """Test connect endpoint error response (ForbiddenError) with WireMock"""
    test_id = "connections.connect.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.connections.connect(
            input={
                "display_name": "x",
                "external_account_id": "x",
                "handle": "x",
                "login_kind": None,
                "platform": "linkedin",
                "social_account_id": "x",
                "token_expires_at": None,
                "vault_ref": "x",
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ConnectSocialAccount", None, 1)


def test_connections_connect_throws_unprocessable_entity_error() -> None:
    """Test connect endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "connections.connect.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.connections.connect(
            input={
                "display_name": "x",
                "external_account_id": "x",
                "handle": "x",
                "login_kind": None,
                "platform": "linkedin",
                "social_account_id": "x",
                "token_expires_at": None,
                "vault_ref": "x",
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ConnectSocialAccount", None, 1)


def test_connections_connect_throws_service_unavailable_error() -> None:
    """Test connect endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "connections.connect.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.connections.connect(
            input={
                "display_name": "x",
                "external_account_id": "x",
                "handle": "x",
                "login_kind": None,
                "platform": "linkedin",
                "social_account_id": "x",
                "token_expires_at": None,
                "vault_ref": "x",
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ConnectSocialAccount", None, 1)


def test_connections_create_connect_link() -> None:
    """Test createConnectLink endpoint with WireMock"""
    test_id = "connections.create_connect_link.0"
    client = get_client(test_id)
    client.connections.create_connect_link(
        command_id="cmd_connect_link_01",
        input={
            "allowed_ad_networks": ["meta"],
            "allowed_platforms": ["linkedin", "instagram", "tiktok"],
            "connect_link_id": "lnk_northstar_q4",
            "expires_at": "2026-12-30T23:59:59.000Z",
            "label": "Northstar Q4 Client Onboarding",
            "max_uses": 5,
            "workspace_id": "ws_northstar",
        },
    )
    verify_request_count(test_id, "POST", "/v1/CreateConnectLink", None, 1)


def test_connections_create_connect_link_throws_bad_request_error() -> None:
    """Test createConnectLink endpoint error response (BadRequestError) with WireMock"""
    test_id = "connections.create_connect_link.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.connections.create_connect_link(
            input={
                "allowed_ad_networks": ["meta", "meta"],
                "allowed_platforms": ["linkedin", "linkedin"],
                "connect_link_id": "x",
                "expires_at": "expiresAt",
                "label": "x",
                "max_uses": 50,
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/CreateConnectLink", None, 1)


def test_connections_create_connect_link_throws_unauthorized_error() -> None:
    """Test createConnectLink endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "connections.create_connect_link.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.connections.create_connect_link(
            input={
                "allowed_ad_networks": ["meta", "meta"],
                "allowed_platforms": ["linkedin", "linkedin"],
                "connect_link_id": "x",
                "expires_at": "expiresAt",
                "label": "x",
                "max_uses": 50,
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/CreateConnectLink", None, 1)


def test_connections_create_connect_link_throws_forbidden_error() -> None:
    """Test createConnectLink endpoint error response (ForbiddenError) with WireMock"""
    test_id = "connections.create_connect_link.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.connections.create_connect_link(
            input={
                "allowed_ad_networks": ["meta", "meta"],
                "allowed_platforms": ["linkedin", "linkedin"],
                "connect_link_id": "x",
                "expires_at": "expiresAt",
                "label": "x",
                "max_uses": 50,
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/CreateConnectLink", None, 1)


def test_connections_create_connect_link_throws_conflict_error() -> None:
    """Test createConnectLink endpoint error response (ConflictError) with WireMock"""
    test_id = "connections.create_connect_link.4"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.connections.create_connect_link(
            input={
                "allowed_ad_networks": ["meta", "meta"],
                "allowed_platforms": ["linkedin", "linkedin"],
                "connect_link_id": "x",
                "expires_at": "expiresAt",
                "label": "x",
                "max_uses": 50,
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/CreateConnectLink", None, 1)


def test_connections_create_connect_link_throws_unprocessable_entity_error() -> None:
    """Test createConnectLink endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "connections.create_connect_link.5"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.connections.create_connect_link(
            input={
                "allowed_ad_networks": ["meta", "meta"],
                "allowed_platforms": ["linkedin", "linkedin"],
                "connect_link_id": "x",
                "expires_at": "expiresAt",
                "label": "x",
                "max_uses": 50,
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/CreateConnectLink", None, 1)


def test_connections_create_connect_link_throws_service_unavailable_error() -> None:
    """Test createConnectLink endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "connections.create_connect_link.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.connections.create_connect_link(
            input={
                "allowed_ad_networks": ["meta", "meta"],
                "allowed_platforms": ["linkedin", "linkedin"],
                "connect_link_id": "x",
                "expires_at": "expiresAt",
                "label": "x",
                "max_uses": 50,
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/CreateConnectLink", None, 1)


def test_connections_disconnect() -> None:
    """Test disconnect endpoint with WireMock"""
    test_id = "connections.disconnect.0"
    client = get_client(test_id)
    client.connections.disconnect(
        input={"social_account_id": "socialAccountId", "workspace_id": "workspaceId"},
    )
    verify_request_count(test_id, "POST", "/v1/DisconnectSocialAccount", None, 1)


def test_connections_disconnect_throws_unauthorized_error() -> None:
    """Test disconnect endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "connections.disconnect.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.connections.disconnect(
            input={"social_account_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/DisconnectSocialAccount", None, 1)


def test_connections_disconnect_throws_forbidden_error() -> None:
    """Test disconnect endpoint error response (ForbiddenError) with WireMock"""
    test_id = "connections.disconnect.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.connections.disconnect(
            input={"social_account_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/DisconnectSocialAccount", None, 1)


def test_connections_disconnect_throws_unprocessable_entity_error() -> None:
    """Test disconnect endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "connections.disconnect.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.connections.disconnect(
            input={"social_account_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/DisconnectSocialAccount", None, 1)


def test_connections_disconnect_throws_service_unavailable_error() -> None:
    """Test disconnect endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "connections.disconnect.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.connections.disconnect(
            input={"social_account_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/DisconnectSocialAccount", None, 1)


def test_connections_resume_social_account() -> None:
    """Test resumeSocialAccount endpoint with WireMock"""
    test_id = "connections.resume_social_account.0"
    client = get_client(test_id)
    client.connections.resume_social_account(
        input={"social_account_id": "socialAccountId", "workspace_id": "workspaceId"},
    )
    verify_request_count(test_id, "POST", "/v1/ResumeSocialAccount", None, 1)


def test_connections_resume_social_account_throws_unauthorized_error() -> None:
    """Test resumeSocialAccount endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "connections.resume_social_account.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.connections.resume_social_account(
            input={"social_account_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ResumeSocialAccount", None, 1)


def test_connections_resume_social_account_throws_forbidden_error() -> None:
    """Test resumeSocialAccount endpoint error response (ForbiddenError) with WireMock"""
    test_id = "connections.resume_social_account.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.connections.resume_social_account(
            input={"social_account_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ResumeSocialAccount", None, 1)


def test_connections_resume_social_account_throws_unprocessable_entity_error() -> None:
    """Test resumeSocialAccount endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "connections.resume_social_account.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.connections.resume_social_account(
            input={"social_account_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ResumeSocialAccount", None, 1)


def test_connections_resume_social_account_throws_service_unavailable_error() -> None:
    """Test resumeSocialAccount endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "connections.resume_social_account.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.connections.resume_social_account(
            input={"social_account_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ResumeSocialAccount", None, 1)


def test_connections_revoke_connect_link() -> None:
    """Test revokeConnectLink endpoint with WireMock"""
    test_id = "connections.revoke_connect_link.0"
    client = get_client(test_id)
    client.connections.revoke_connect_link(
        input={"connect_link_id": "connectLinkId", "workspace_id": "workspaceId"},
    )
    verify_request_count(test_id, "POST", "/v1/RevokeConnectLink", None, 1)


def test_connections_revoke_connect_link_throws_unauthorized_error() -> None:
    """Test revokeConnectLink endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "connections.revoke_connect_link.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.connections.revoke_connect_link(
            input={"connect_link_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RevokeConnectLink", None, 1)


def test_connections_revoke_connect_link_throws_forbidden_error() -> None:
    """Test revokeConnectLink endpoint error response (ForbiddenError) with WireMock"""
    test_id = "connections.revoke_connect_link.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.connections.revoke_connect_link(
            input={"connect_link_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RevokeConnectLink", None, 1)


def test_connections_revoke_connect_link_throws_unprocessable_entity_error() -> None:
    """Test revokeConnectLink endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "connections.revoke_connect_link.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.connections.revoke_connect_link(
            input={"connect_link_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RevokeConnectLink", None, 1)


def test_connections_revoke_connect_link_throws_service_unavailable_error() -> None:
    """Test revokeConnectLink endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "connections.revoke_connect_link.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.connections.revoke_connect_link(
            input={"connect_link_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RevokeConnectLink", None, 1)


def test_connections_set_x_analytics_opt_in() -> None:
    """Test setXAnalyticsOptIn endpoint with WireMock"""
    test_id = "connections.set_x_analytics_opt_in.0"
    client = get_client(test_id)
    client.connections.set_x_analytics_opt_in(
        input={"enabled": True, "social_account_id": "socialAccountId", "workspace_id": "workspaceId"},
    )
    verify_request_count(test_id, "POST", "/v1/SetXAnalyticsOptIn", None, 1)


def test_connections_set_x_analytics_opt_in_throws_unauthorized_error() -> None:
    """Test setXAnalyticsOptIn endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "connections.set_x_analytics_opt_in.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.connections.set_x_analytics_opt_in(
            input={"enabled": True, "social_account_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/SetXAnalyticsOptIn", None, 1)


def test_connections_set_x_analytics_opt_in_throws_forbidden_error() -> None:
    """Test setXAnalyticsOptIn endpoint error response (ForbiddenError) with WireMock"""
    test_id = "connections.set_x_analytics_opt_in.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.connections.set_x_analytics_opt_in(
            input={"enabled": True, "social_account_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/SetXAnalyticsOptIn", None, 1)


def test_connections_set_x_analytics_opt_in_throws_unprocessable_entity_error() -> None:
    """Test setXAnalyticsOptIn endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "connections.set_x_analytics_opt_in.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.connections.set_x_analytics_opt_in(
            input={"enabled": True, "social_account_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/SetXAnalyticsOptIn", None, 1)


def test_connections_set_x_analytics_opt_in_throws_service_unavailable_error() -> None:
    """Test setXAnalyticsOptIn endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "connections.set_x_analytics_opt_in.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.connections.set_x_analytics_opt_in(
            input={"enabled": True, "social_account_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/SetXAnalyticsOptIn", None, 1)


def test_connections_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "connections.get.0"
    client = get_client(test_id)
    client.connections.get(
        key="key",
    )
    verify_request_count(test_id, "GET", "/v1/WorkspaceConnections/key", None, 1)


def test_connections_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "connections.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.connections.get(
            key="key",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceConnections/key", None, 1)


def test_connections_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "connections.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.connections.get(
            key="key",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceConnections/key", None, 1)


def test_connections_get_throws_unprocessable_entity_error() -> None:
    """Test get endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "connections.get.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.connections.get(
            key="key",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceConnections/key", None, 1)


def test_connections_get_throws_service_unavailable_error() -> None:
    """Test get endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "connections.get.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.connections.get(
            key="key",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceConnections/key", None, 1)


def test_connections_watch() -> None:
    """Test watch endpoint with WireMock"""
    test_id = "connections.watch.0"
    client = get_client(test_id)
    for _ in client.connections.watch(
        key="key",
    ):
        pass
    verify_request_count(test_id, "GET", "/v1/WorkspaceConnections/key/watch", None, 1)


def test_connections_watch_throws_unauthorized_error() -> None:
    """Test watch endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "connections.watch.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        for _ in client.connections.watch(
            key="key",
        ):
            pass
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceConnections/key/watch", None, 1)


def test_connections_watch_throws_forbidden_error() -> None:
    """Test watch endpoint error response (ForbiddenError) with WireMock"""
    test_id = "connections.watch.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        for _ in client.connections.watch(
            key="key",
        ):
            pass
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceConnections/key/watch", None, 1)


def test_connections_watch_throws_service_unavailable_error() -> None:
    """Test watch endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "connections.watch.3"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        for _ in client.connections.watch(
            key="key",
        ):
            pass
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceConnections/key/watch", None, 1)
