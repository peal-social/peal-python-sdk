import pytest
from .conftest import get_client, verify_request_count

from peal_social import (
    ConflictError,
    ForbiddenError,
    ServiceUnavailableError,
    UnauthorizedError,
    UnprocessableEntityError,
)
from peal_social.core.jsonable_encoder import jsonable_encoder


def test_workspaces_accept_invitation() -> None:
    """Test acceptInvitation endpoint with WireMock"""
    test_id = "workspaces.accept_invitation.0"
    client = get_client(test_id)
    client.workspaces.accept_invitation(
        input={"email": "email", "invitation_id": "invitationId", "user_id": "userId", "workspace_id": "workspaceId"},
    )
    verify_request_count(test_id, "POST", "/v1/AcceptInvitation", None, 1)


def test_workspaces_accept_invitation_throws_unauthorized_error() -> None:
    """Test acceptInvitation endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "workspaces.accept_invitation.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.workspaces.accept_invitation(
            input={"email": "x", "invitation_id": "x", "user_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/AcceptInvitation", None, 1)


def test_workspaces_accept_invitation_throws_forbidden_error() -> None:
    """Test acceptInvitation endpoint error response (ForbiddenError) with WireMock"""
    test_id = "workspaces.accept_invitation.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.workspaces.accept_invitation(
            input={"email": "x", "invitation_id": "x", "user_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/AcceptInvitation", None, 1)


def test_workspaces_accept_invitation_throws_unprocessable_entity_error() -> None:
    """Test acceptInvitation endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "workspaces.accept_invitation.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.workspaces.accept_invitation(
            input={"email": "x", "invitation_id": "x", "user_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/AcceptInvitation", None, 1)


def test_workspaces_accept_invitation_throws_service_unavailable_error() -> None:
    """Test acceptInvitation endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "workspaces.accept_invitation.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.workspaces.accept_invitation(
            input={"email": "x", "invitation_id": "x", "user_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/AcceptInvitation", None, 1)


def test_workspaces_change_member_role() -> None:
    """Test changeMemberRole endpoint with WireMock"""
    test_id = "workspaces.change_member_role.0"
    client = get_client(test_id)
    client.workspaces.change_member_role(
        input={"role": "owner", "user_id": "userId", "workspace_id": "workspaceId"},
    )
    verify_request_count(test_id, "POST", "/v1/ChangeMemberRole", None, 1)


def test_workspaces_change_member_role_throws_unauthorized_error() -> None:
    """Test changeMemberRole endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "workspaces.change_member_role.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.workspaces.change_member_role(
            input={"role": "owner", "user_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ChangeMemberRole", None, 1)


def test_workspaces_change_member_role_throws_forbidden_error() -> None:
    """Test changeMemberRole endpoint error response (ForbiddenError) with WireMock"""
    test_id = "workspaces.change_member_role.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.workspaces.change_member_role(
            input={"role": "owner", "user_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ChangeMemberRole", None, 1)


def test_workspaces_change_member_role_throws_unprocessable_entity_error() -> None:
    """Test changeMemberRole endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "workspaces.change_member_role.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.workspaces.change_member_role(
            input={"role": "owner", "user_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ChangeMemberRole", None, 1)


def test_workspaces_change_member_role_throws_service_unavailable_error() -> None:
    """Test changeMemberRole endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "workspaces.change_member_role.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.workspaces.change_member_role(
            input={"role": "owner", "user_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ChangeMemberRole", None, 1)


def test_workspaces_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "workspaces.create.0"
    client = get_client(test_id)
    client.workspaces.create(
        input={"name": "name", "owner_id": "ownerId", "slug": "slug", "time_zone": "timeZone"},
    )
    verify_request_count(test_id, "POST", "/v1/CreateWorkspace", None, 1)


def test_workspaces_create_throws_unauthorized_error() -> None:
    """Test create endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "workspaces.create.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.workspaces.create(
            input={"name": "x", "owner_id": "x", "slug": "slug", "time_zone": "timeZone"},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/CreateWorkspace", None, 1)


def test_workspaces_create_throws_forbidden_error() -> None:
    """Test create endpoint error response (ForbiddenError) with WireMock"""
    test_id = "workspaces.create.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.workspaces.create(
            input={"name": "x", "owner_id": "x", "slug": "slug", "time_zone": "timeZone"},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/CreateWorkspace", None, 1)


def test_workspaces_create_throws_unprocessable_entity_error() -> None:
    """Test create endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "workspaces.create.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.workspaces.create(
            input={"name": "x", "owner_id": "x", "slug": "slug", "time_zone": "timeZone"},
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/CreateWorkspace", None, 1)


def test_workspaces_create_throws_service_unavailable_error() -> None:
    """Test create endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "workspaces.create.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.workspaces.create(
            input={"name": "x", "owner_id": "x", "slug": "slug", "time_zone": "timeZone"},
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/CreateWorkspace", None, 1)


def test_workspaces_erase() -> None:
    """Test erase endpoint with WireMock"""
    test_id = "workspaces.erase.0"
    client = get_client(test_id)
    client.workspaces.erase(
        input={"workspace_id": "workspaceId"},
    )
    verify_request_count(test_id, "POST", "/v1/EraseWorkspace", None, 1)


def test_workspaces_erase_throws_unauthorized_error() -> None:
    """Test erase endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "workspaces.erase.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.workspaces.erase(
            input={"workspace_id": "x"},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/EraseWorkspace", None, 1)


def test_workspaces_erase_throws_forbidden_error() -> None:
    """Test erase endpoint error response (ForbiddenError) with WireMock"""
    test_id = "workspaces.erase.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.workspaces.erase(
            input={"workspace_id": "x"},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/EraseWorkspace", None, 1)


def test_workspaces_erase_throws_unprocessable_entity_error() -> None:
    """Test erase endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "workspaces.erase.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.workspaces.erase(
            input={"workspace_id": "x"},
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/EraseWorkspace", None, 1)


def test_workspaces_erase_throws_service_unavailable_error() -> None:
    """Test erase endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "workspaces.erase.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.workspaces.erase(
            input={"workspace_id": "x"},
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/EraseWorkspace", None, 1)


def test_workspaces_invite_member() -> None:
    """Test inviteMember endpoint with WireMock"""
    test_id = "workspaces.invite_member.0"
    client = get_client(test_id)
    client.workspaces.invite_member(
        input={"email": "email", "invitation_id": "invitationId", "role": "owner", "workspace_id": "workspaceId"},
    )
    verify_request_count(test_id, "POST", "/v1/InviteMember", None, 1)


def test_workspaces_invite_member_throws_unauthorized_error() -> None:
    """Test inviteMember endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "workspaces.invite_member.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.workspaces.invite_member(
            input={"email": "email", "invitation_id": "x", "role": "owner", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/InviteMember", None, 1)


def test_workspaces_invite_member_throws_forbidden_error() -> None:
    """Test inviteMember endpoint error response (ForbiddenError) with WireMock"""
    test_id = "workspaces.invite_member.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.workspaces.invite_member(
            input={"email": "email", "invitation_id": "x", "role": "owner", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/InviteMember", None, 1)


def test_workspaces_invite_member_throws_conflict_error() -> None:
    """Test inviteMember endpoint error response (ConflictError) with WireMock"""
    test_id = "workspaces.invite_member.3"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.workspaces.invite_member(
            input={"email": "email", "invitation_id": "x", "role": "owner", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/InviteMember", None, 1)


def test_workspaces_invite_member_throws_unprocessable_entity_error() -> None:
    """Test inviteMember endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "workspaces.invite_member.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.workspaces.invite_member(
            input={"email": "email", "invitation_id": "x", "role": "owner", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/InviteMember", None, 1)


def test_workspaces_invite_member_throws_service_unavailable_error() -> None:
    """Test inviteMember endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "workspaces.invite_member.5"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.workspaces.invite_member(
            input={"email": "email", "invitation_id": "x", "role": "owner", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/InviteMember", None, 1)


def test_workspaces_issue_api_key() -> None:
    """Test issueApiKey endpoint with WireMock"""
    test_id = "workspaces.issue_api_key.0"
    client = get_client(test_id)
    client.workspaces.issue_api_key(
        input={
            "api_key_id": "apiKeyId",
            "digest": "digest",
            "label": "label",
            "prefix": "prefix",
            "scopes": ["workspace:read"],
            "workspace_id": "workspaceId",
        },
    )
    verify_request_count(test_id, "POST", "/v1/IssueApiKey", None, 1)


def test_workspaces_issue_api_key_throws_unauthorized_error() -> None:
    """Test issueApiKey endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "workspaces.issue_api_key.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.workspaces.issue_api_key(
            input={
                "api_key_id": "x",
                "digest": "x",
                "label": "x",
                "prefix": "x",
                "scopes": ["workspace:read", "workspace:read"],
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/IssueApiKey", None, 1)


def test_workspaces_issue_api_key_throws_forbidden_error() -> None:
    """Test issueApiKey endpoint error response (ForbiddenError) with WireMock"""
    test_id = "workspaces.issue_api_key.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.workspaces.issue_api_key(
            input={
                "api_key_id": "x",
                "digest": "x",
                "label": "x",
                "prefix": "x",
                "scopes": ["workspace:read", "workspace:read"],
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/IssueApiKey", None, 1)


def test_workspaces_issue_api_key_throws_conflict_error() -> None:
    """Test issueApiKey endpoint error response (ConflictError) with WireMock"""
    test_id = "workspaces.issue_api_key.3"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.workspaces.issue_api_key(
            input={
                "api_key_id": "x",
                "digest": "x",
                "label": "x",
                "prefix": "x",
                "scopes": ["workspace:read", "workspace:read"],
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/IssueApiKey", None, 1)


def test_workspaces_issue_api_key_throws_unprocessable_entity_error() -> None:
    """Test issueApiKey endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "workspaces.issue_api_key.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.workspaces.issue_api_key(
            input={
                "api_key_id": "x",
                "digest": "x",
                "label": "x",
                "prefix": "x",
                "scopes": ["workspace:read", "workspace:read"],
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/IssueApiKey", None, 1)


def test_workspaces_issue_api_key_throws_service_unavailable_error() -> None:
    """Test issueApiKey endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "workspaces.issue_api_key.5"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.workspaces.issue_api_key(
            input={
                "api_key_id": "x",
                "digest": "x",
                "label": "x",
                "prefix": "x",
                "scopes": ["workspace:read", "workspace:read"],
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/IssueApiKey", None, 1)


def test_workspaces_remove_member() -> None:
    """Test removeMember endpoint with WireMock"""
    test_id = "workspaces.remove_member.0"
    client = get_client(test_id)
    client.workspaces.remove_member(
        input={"user_id": "userId", "workspace_id": "workspaceId"},
    )
    verify_request_count(test_id, "POST", "/v1/RemoveMember", None, 1)


def test_workspaces_remove_member_throws_unauthorized_error() -> None:
    """Test removeMember endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "workspaces.remove_member.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.workspaces.remove_member(
            input={"user_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RemoveMember", None, 1)


def test_workspaces_remove_member_throws_forbidden_error() -> None:
    """Test removeMember endpoint error response (ForbiddenError) with WireMock"""
    test_id = "workspaces.remove_member.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.workspaces.remove_member(
            input={"user_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RemoveMember", None, 1)


def test_workspaces_remove_member_throws_unprocessable_entity_error() -> None:
    """Test removeMember endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "workspaces.remove_member.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.workspaces.remove_member(
            input={"user_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RemoveMember", None, 1)


def test_workspaces_remove_member_throws_service_unavailable_error() -> None:
    """Test removeMember endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "workspaces.remove_member.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.workspaces.remove_member(
            input={"user_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RemoveMember", None, 1)


def test_workspaces_rename() -> None:
    """Test rename endpoint with WireMock"""
    test_id = "workspaces.rename.0"
    client = get_client(test_id)
    client.workspaces.rename(
        input={"name": "name", "time_zone": "timeZone", "workspace_id": "workspaceId"},
    )
    verify_request_count(test_id, "POST", "/v1/RenameWorkspace", None, 1)


def test_workspaces_rename_throws_unauthorized_error() -> None:
    """Test rename endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "workspaces.rename.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.workspaces.rename(
            input={"name": "x", "time_zone": "timeZone", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RenameWorkspace", None, 1)


def test_workspaces_rename_throws_forbidden_error() -> None:
    """Test rename endpoint error response (ForbiddenError) with WireMock"""
    test_id = "workspaces.rename.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.workspaces.rename(
            input={"name": "x", "time_zone": "timeZone", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RenameWorkspace", None, 1)


def test_workspaces_rename_throws_unprocessable_entity_error() -> None:
    """Test rename endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "workspaces.rename.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.workspaces.rename(
            input={"name": "x", "time_zone": "timeZone", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RenameWorkspace", None, 1)


def test_workspaces_rename_throws_service_unavailable_error() -> None:
    """Test rename endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "workspaces.rename.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.workspaces.rename(
            input={"name": "x", "time_zone": "timeZone", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RenameWorkspace", None, 1)


def test_workspaces_revoke_api_key() -> None:
    """Test revokeApiKey endpoint with WireMock"""
    test_id = "workspaces.revoke_api_key.0"
    client = get_client(test_id)
    client.workspaces.revoke_api_key(
        input={"api_key_id": "apiKeyId", "workspace_id": "workspaceId"},
    )
    verify_request_count(test_id, "POST", "/v1/RevokeApiKey", None, 1)


def test_workspaces_revoke_api_key_throws_unauthorized_error() -> None:
    """Test revokeApiKey endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "workspaces.revoke_api_key.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.workspaces.revoke_api_key(
            input={"api_key_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RevokeApiKey", None, 1)


def test_workspaces_revoke_api_key_throws_forbidden_error() -> None:
    """Test revokeApiKey endpoint error response (ForbiddenError) with WireMock"""
    test_id = "workspaces.revoke_api_key.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.workspaces.revoke_api_key(
            input={"api_key_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RevokeApiKey", None, 1)


def test_workspaces_revoke_api_key_throws_unprocessable_entity_error() -> None:
    """Test revokeApiKey endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "workspaces.revoke_api_key.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.workspaces.revoke_api_key(
            input={"api_key_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RevokeApiKey", None, 1)


def test_workspaces_revoke_api_key_throws_service_unavailable_error() -> None:
    """Test revokeApiKey endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "workspaces.revoke_api_key.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.workspaces.revoke_api_key(
            input={"api_key_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RevokeApiKey", None, 1)


def test_workspaces_revoke_invitation() -> None:
    """Test revokeInvitation endpoint with WireMock"""
    test_id = "workspaces.revoke_invitation.0"
    client = get_client(test_id)
    client.workspaces.revoke_invitation(
        input={"invitation_id": "invitationId", "workspace_id": "workspaceId"},
    )
    verify_request_count(test_id, "POST", "/v1/RevokeInvitation", None, 1)


def test_workspaces_revoke_invitation_throws_unauthorized_error() -> None:
    """Test revokeInvitation endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "workspaces.revoke_invitation.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.workspaces.revoke_invitation(
            input={"invitation_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RevokeInvitation", None, 1)


def test_workspaces_revoke_invitation_throws_forbidden_error() -> None:
    """Test revokeInvitation endpoint error response (ForbiddenError) with WireMock"""
    test_id = "workspaces.revoke_invitation.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.workspaces.revoke_invitation(
            input={"invitation_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RevokeInvitation", None, 1)


def test_workspaces_revoke_invitation_throws_unprocessable_entity_error() -> None:
    """Test revokeInvitation endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "workspaces.revoke_invitation.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.workspaces.revoke_invitation(
            input={"invitation_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RevokeInvitation", None, 1)


def test_workspaces_revoke_invitation_throws_service_unavailable_error() -> None:
    """Test revokeInvitation endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "workspaces.revoke_invitation.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.workspaces.revoke_invitation(
            input={"invitation_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RevokeInvitation", None, 1)


def test_workspaces_get_keys() -> None:
    """Test getKeys endpoint with WireMock"""
    test_id = "workspaces.get_keys.0"
    client = get_client(test_id)
    client.workspaces.get_keys(
        key="key",
    )
    verify_request_count(test_id, "GET", "/v1/WorkspaceKeys/key", None, 1)


def test_workspaces_get_keys_throws_unauthorized_error() -> None:
    """Test getKeys endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "workspaces.get_keys.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.workspaces.get_keys(
            key="key",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceKeys/key", None, 1)


def test_workspaces_get_keys_throws_forbidden_error() -> None:
    """Test getKeys endpoint error response (ForbiddenError) with WireMock"""
    test_id = "workspaces.get_keys.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.workspaces.get_keys(
            key="key",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceKeys/key", None, 1)


def test_workspaces_get_keys_throws_unprocessable_entity_error() -> None:
    """Test getKeys endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "workspaces.get_keys.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.workspaces.get_keys(
            key="key",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceKeys/key", None, 1)


def test_workspaces_get_keys_throws_service_unavailable_error() -> None:
    """Test getKeys endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "workspaces.get_keys.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.workspaces.get_keys(
            key="key",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceKeys/key", None, 1)


def test_workspaces_get_members() -> None:
    """Test getMembers endpoint with WireMock"""
    test_id = "workspaces.get_members.0"
    client = get_client(test_id)
    client.workspaces.get_members(
        key="key",
    )
    verify_request_count(test_id, "GET", "/v1/WorkspaceMembers/key", None, 1)


def test_workspaces_get_members_throws_unauthorized_error() -> None:
    """Test getMembers endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "workspaces.get_members.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.workspaces.get_members(
            key="key",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceMembers/key", None, 1)


def test_workspaces_get_members_throws_forbidden_error() -> None:
    """Test getMembers endpoint error response (ForbiddenError) with WireMock"""
    test_id = "workspaces.get_members.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.workspaces.get_members(
            key="key",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceMembers/key", None, 1)


def test_workspaces_get_members_throws_unprocessable_entity_error() -> None:
    """Test getMembers endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "workspaces.get_members.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.workspaces.get_members(
            key="key",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceMembers/key", None, 1)


def test_workspaces_get_members_throws_service_unavailable_error() -> None:
    """Test getMembers endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "workspaces.get_members.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.workspaces.get_members(
            key="key",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceMembers/key", None, 1)
