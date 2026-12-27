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


def test_ads_propose_change_sheet() -> None:
    """Test proposeChangeSheet endpoint with WireMock"""
    test_id = "ads.propose_change_sheet.0"
    client = get_client(test_id)
    client.ads.propose_change_sheet(
        ad_account_id="adAccountId",
        currency="currency",
        current_value="currentValue",
        field="field",
        kind="pauseCampaign",
        network="meta",
        proposed_value="proposedValue",
        rationale="rationale",
        target_ref="targetRef",
    )
    verify_request_count(test_id, "POST", "/v1/ads/change-sheets", None, 1)


def test_ads_propose_change_sheet_throws_bad_request_error() -> None:
    """Test proposeChangeSheet endpoint error response (BadRequestError) with WireMock"""
    test_id = "ads.propose_change_sheet.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.ads.propose_change_sheet(
            ad_account_id="x",
            currency="currency",
            current_value="currentValue",
            field="x",
            kind="pauseCampaign",
            network="meta",
            proposed_value="proposedValue",
            rationale="x",
            target_ref="x",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ads/change-sheets", None, 1)


def test_ads_propose_change_sheet_throws_unauthorized_error() -> None:
    """Test proposeChangeSheet endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "ads.propose_change_sheet.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.ads.propose_change_sheet(
            ad_account_id="x",
            currency="currency",
            current_value="currentValue",
            field="x",
            kind="pauseCampaign",
            network="meta",
            proposed_value="proposedValue",
            rationale="x",
            target_ref="x",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ads/change-sheets", None, 1)


def test_ads_propose_change_sheet_throws_forbidden_error() -> None:
    """Test proposeChangeSheet endpoint error response (ForbiddenError) with WireMock"""
    test_id = "ads.propose_change_sheet.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.ads.propose_change_sheet(
            ad_account_id="x",
            currency="currency",
            current_value="currentValue",
            field="x",
            kind="pauseCampaign",
            network="meta",
            proposed_value="proposedValue",
            rationale="x",
            target_ref="x",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ads/change-sheets", None, 1)


def test_ads_propose_change_sheet_throws_not_found_error() -> None:
    """Test proposeChangeSheet endpoint error response (NotFoundError) with WireMock"""
    test_id = "ads.propose_change_sheet.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.ads.propose_change_sheet(
            ad_account_id="x",
            currency="currency",
            current_value="currentValue",
            field="x",
            kind="pauseCampaign",
            network="meta",
            proposed_value="proposedValue",
            rationale="x",
            target_ref="x",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiNotFoundError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "POST", "/v1/ads/change-sheets", None, 1)


def test_ads_propose_change_sheet_throws_conflict_error() -> None:
    """Test proposeChangeSheet endpoint error response (ConflictError) with WireMock"""
    test_id = "ads.propose_change_sheet.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.ads.propose_change_sheet(
            ad_account_id="x",
            currency="currency",
            current_value="currentValue",
            field="x",
            kind="pauseCampaign",
            network="meta",
            proposed_value="proposedValue",
            rationale="x",
            target_ref="x",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ads/change-sheets", None, 1)


def test_ads_propose_change_sheet_throws_service_unavailable_error() -> None:
    """Test proposeChangeSheet endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "ads.propose_change_sheet.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.ads.propose_change_sheet(
            ad_account_id="x",
            currency="currency",
            current_value="currentValue",
            field="x",
            kind="pauseCampaign",
            network="meta",
            proposed_value="proposedValue",
            rationale="x",
            target_ref="x",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ads/change-sheets", None, 1)


def test_ads_get_change_sheet() -> None:
    """Test getChangeSheet endpoint with WireMock"""
    test_id = "ads.get_change_sheet.0"
    client = get_client(test_id)
    client.ads.get_change_sheet(
        change_sheet_id="changeSheetId",
    )
    verify_request_count(test_id, "GET", "/v1/ads/change-sheets/changeSheetId", None, 1)


def test_ads_get_change_sheet_throws_bad_request_error() -> None:
    """Test getChangeSheet endpoint error response (BadRequestError) with WireMock"""
    test_id = "ads.get_change_sheet.1"
    client = get_client(test_id)
    with pytest.raises(BadRequestError) as exc_info:
        client.ads.get_change_sheet(
            change_sheet_id="changeSheetId",
        )
    assert exc_info.value.status_code == 400
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/ads/change-sheets/changeSheetId", None, 1)


def test_ads_get_change_sheet_throws_unauthorized_error() -> None:
    """Test getChangeSheet endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "ads.get_change_sheet.2"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.ads.get_change_sheet(
            change_sheet_id="changeSheetId",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/ads/change-sheets/changeSheetId", None, 1)


def test_ads_get_change_sheet_throws_forbidden_error() -> None:
    """Test getChangeSheet endpoint error response (ForbiddenError) with WireMock"""
    test_id = "ads.get_change_sheet.3"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.ads.get_change_sheet(
            change_sheet_id="changeSheetId",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/ads/change-sheets/changeSheetId", None, 1)


def test_ads_get_change_sheet_throws_not_found_error() -> None:
    """Test getChangeSheet endpoint error response (NotFoundError) with WireMock"""
    test_id = "ads.get_change_sheet.4"
    client = get_client(test_id)
    with pytest.raises(NotFoundError) as exc_info:
        client.ads.get_change_sheet(
            change_sheet_id="changeSheetId",
        )
    assert exc_info.value.status_code == 404
    assert jsonable_encoder(exc_info.value.body) == {
        "_tag": "ApiNotFoundError",
        "error": {"code": "INVALID_REQUEST", "message": "x", "retryable": True},
    }
    verify_request_count(test_id, "GET", "/v1/ads/change-sheets/changeSheetId", None, 1)


def test_ads_get_change_sheet_throws_conflict_error() -> None:
    """Test getChangeSheet endpoint error response (ConflictError) with WireMock"""
    test_id = "ads.get_change_sheet.5"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.ads.get_change_sheet(
            change_sheet_id="changeSheetId",
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/ads/change-sheets/changeSheetId", None, 1)


def test_ads_get_change_sheet_throws_service_unavailable_error() -> None:
    """Test getChangeSheet endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "ads.get_change_sheet.6"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.ads.get_change_sheet(
            change_sheet_id="changeSheetId",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/ads/change-sheets/changeSheetId", None, 1)


def test_ads_approve_change() -> None:
    """Test approveChange endpoint with WireMock"""
    test_id = "ads.approve_change.0"
    client = get_client(test_id)
    client.ads.approve_change(
        command_id="cmd_approve_prop_meta_01",
        consistency="strong",
        input={
            "ad_account_id": "ad_meta_northstar",
            "expected_daily_budget_cents": 12000,
            "proposal_id": "prop_meta_01",
            "remaining_days_in_month": 15,
            "workspace_id": "ws_northstar",
        },
    )
    verify_request_count(test_id, "POST", "/v1/ApproveAdChange", None, 1)


def test_ads_approve_change_throws_unauthorized_error() -> None:
    """Test approveChange endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "ads.approve_change.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.ads.approve_change(
            input={"ad_account_id": "x", "expected_daily_budget_cents": 1, "proposal_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ApproveAdChange", None, 1)


def test_ads_approve_change_throws_forbidden_error() -> None:
    """Test approveChange endpoint error response (ForbiddenError) with WireMock"""
    test_id = "ads.approve_change.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.ads.approve_change(
            input={"ad_account_id": "x", "expected_daily_budget_cents": 1, "proposal_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ApproveAdChange", None, 1)


def test_ads_approve_change_throws_unprocessable_entity_error() -> None:
    """Test approveChange endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "ads.approve_change.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.ads.approve_change(
            input={"ad_account_id": "x", "expected_daily_budget_cents": 1, "proposal_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ApproveAdChange", None, 1)


def test_ads_approve_change_throws_service_unavailable_error() -> None:
    """Test approveChange endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "ads.approve_change.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.ads.approve_change(
            input={"ad_account_id": "x", "expected_daily_budget_cents": 1, "proposal_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ApproveAdChange", None, 1)


def test_ads_configure_writes() -> None:
    """Test configureWrites endpoint with WireMock"""
    test_id = "ads.configure_writes.0"
    client = get_client(test_id)
    client.ads.configure_writes(
        input={
            "ad_account_id": "adAccountId",
            "daily_budget_cap_cents": 1,
            "enable_writes": True,
            "monthly_spend_ceiling_cents": 1,
            "workspace_id": "workspaceId",
        },
    )
    verify_request_count(test_id, "POST", "/v1/ConfigureAdAccountWrites", None, 1)


def test_ads_configure_writes_throws_unauthorized_error() -> None:
    """Test configureWrites endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "ads.configure_writes.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.ads.configure_writes(
            input={
                "ad_account_id": "x",
                "daily_budget_cap_cents": 1,
                "enable_writes": True,
                "monthly_spend_ceiling_cents": 1,
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ConfigureAdAccountWrites", None, 1)


def test_ads_configure_writes_throws_forbidden_error() -> None:
    """Test configureWrites endpoint error response (ForbiddenError) with WireMock"""
    test_id = "ads.configure_writes.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.ads.configure_writes(
            input={
                "ad_account_id": "x",
                "daily_budget_cap_cents": 1,
                "enable_writes": True,
                "monthly_spend_ceiling_cents": 1,
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ConfigureAdAccountWrites", None, 1)


def test_ads_configure_writes_throws_unprocessable_entity_error() -> None:
    """Test configureWrites endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "ads.configure_writes.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.ads.configure_writes(
            input={
                "ad_account_id": "x",
                "daily_budget_cap_cents": 1,
                "enable_writes": True,
                "monthly_spend_ceiling_cents": 1,
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ConfigureAdAccountWrites", None, 1)


def test_ads_configure_writes_throws_service_unavailable_error() -> None:
    """Test configureWrites endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "ads.configure_writes.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.ads.configure_writes(
            input={
                "ad_account_id": "x",
                "daily_budget_cap_cents": 1,
                "enable_writes": True,
                "monthly_spend_ceiling_cents": 1,
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ConfigureAdAccountWrites", None, 1)


def test_ads_connect_account() -> None:
    """Test connectAccount endpoint with WireMock"""
    test_id = "ads.connect_account.0"
    client = get_client(test_id)
    client.ads.connect_account(
        input={
            "ad_account_id": "adAccountId",
            "default_attribution_window": "1d_view_7d_click",
            "display_name": "displayName",
            "external_account_id": "externalAccountId",
            "network": "meta",
            "vault_ref": "vaultRef",
            "workspace_id": "workspaceId",
        },
    )
    verify_request_count(test_id, "POST", "/v1/ConnectAdAccount", None, 1)


def test_ads_connect_account_throws_unauthorized_error() -> None:
    """Test connectAccount endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "ads.connect_account.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.ads.connect_account(
            input={
                "ad_account_id": "x",
                "default_attribution_window": "1d_view_7d_click",
                "display_name": "x",
                "external_account_id": "x",
                "network": "meta",
                "vault_ref": "x",
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ConnectAdAccount", None, 1)


def test_ads_connect_account_throws_forbidden_error() -> None:
    """Test connectAccount endpoint error response (ForbiddenError) with WireMock"""
    test_id = "ads.connect_account.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.ads.connect_account(
            input={
                "ad_account_id": "x",
                "default_attribution_window": "1d_view_7d_click",
                "display_name": "x",
                "external_account_id": "x",
                "network": "meta",
                "vault_ref": "x",
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ConnectAdAccount", None, 1)


def test_ads_connect_account_throws_conflict_error() -> None:
    """Test connectAccount endpoint error response (ConflictError) with WireMock"""
    test_id = "ads.connect_account.3"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.ads.connect_account(
            input={
                "ad_account_id": "x",
                "default_attribution_window": "1d_view_7d_click",
                "display_name": "x",
                "external_account_id": "x",
                "network": "meta",
                "vault_ref": "x",
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ConnectAdAccount", None, 1)


def test_ads_connect_account_throws_unprocessable_entity_error() -> None:
    """Test connectAccount endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "ads.connect_account.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.ads.connect_account(
            input={
                "ad_account_id": "x",
                "default_attribution_window": "1d_view_7d_click",
                "display_name": "x",
                "external_account_id": "x",
                "network": "meta",
                "vault_ref": "x",
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ConnectAdAccount", None, 1)


def test_ads_connect_account_throws_service_unavailable_error() -> None:
    """Test connectAccount endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "ads.connect_account.5"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.ads.connect_account(
            input={
                "ad_account_id": "x",
                "default_attribution_window": "1d_view_7d_click",
                "display_name": "x",
                "external_account_id": "x",
                "network": "meta",
                "vault_ref": "x",
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ConnectAdAccount", None, 1)


def test_ads_disconnect_account() -> None:
    """Test disconnectAccount endpoint with WireMock"""
    test_id = "ads.disconnect_account.0"
    client = get_client(test_id)
    client.ads.disconnect_account(
        input={"ad_account_id": "adAccountId", "workspace_id": "workspaceId"},
    )
    verify_request_count(test_id, "POST", "/v1/DisconnectAdAccount", None, 1)


def test_ads_disconnect_account_throws_unauthorized_error() -> None:
    """Test disconnectAccount endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "ads.disconnect_account.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.ads.disconnect_account(
            input={"ad_account_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/DisconnectAdAccount", None, 1)


def test_ads_disconnect_account_throws_forbidden_error() -> None:
    """Test disconnectAccount endpoint error response (ForbiddenError) with WireMock"""
    test_id = "ads.disconnect_account.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.ads.disconnect_account(
            input={"ad_account_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/DisconnectAdAccount", None, 1)


def test_ads_disconnect_account_throws_unprocessable_entity_error() -> None:
    """Test disconnectAccount endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "ads.disconnect_account.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.ads.disconnect_account(
            input={"ad_account_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/DisconnectAdAccount", None, 1)


def test_ads_disconnect_account_throws_service_unavailable_error() -> None:
    """Test disconnectAccount endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "ads.disconnect_account.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.ads.disconnect_account(
            input={"ad_account_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/DisconnectAdAccount", None, 1)


def test_ads_propose_change() -> None:
    """Test proposeChange endpoint with WireMock"""
    test_id = "ads.propose_change.0"
    client = get_client(test_id)
    client.ads.propose_change(
        command_id="cmd_propose_meta_01",
        input={
            "ad_account_id": "ad_meta_northstar",
            "campaign_id": "cmp_meta_retarg",
            "current_value": "$100/day",
            "estimated_daily_spend_delta_cents": 2000,
            "field": "dailyBudgetUsd",
            "kind": "updateBudget",
            "linked_post_id": None,
            "network": "meta",
            "proposal_id": "prop_meta_01",
            "proposed_daily_budget_cents": 12000,
            "proposed_value": "$120/day",
            "rationale": "Return on ad spend reached 3.8x over the last seven days.",
            "target_ref": "adset_q4_retarg",
            "workspace_id": "ws_northstar",
        },
    )
    verify_request_count(test_id, "POST", "/v1/ProposeAdChange", None, 1)


def test_ads_propose_change_throws_unauthorized_error() -> None:
    """Test proposeChange endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "ads.propose_change.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.ads.propose_change(
            input={
                "ad_account_id": "x",
                "campaign_id": None,
                "current_value": "currentValue",
                "estimated_daily_spend_delta_cents": 1,
                "field": "x",
                "kind": "pauseCampaign",
                "linked_post_id": None,
                "network": "meta",
                "proposal_id": "x",
                "proposed_daily_budget_cents": 1,
                "proposed_value": "proposedValue",
                "rationale": "x",
                "target_ref": "x",
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ProposeAdChange", None, 1)


def test_ads_propose_change_throws_forbidden_error() -> None:
    """Test proposeChange endpoint error response (ForbiddenError) with WireMock"""
    test_id = "ads.propose_change.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.ads.propose_change(
            input={
                "ad_account_id": "x",
                "campaign_id": None,
                "current_value": "currentValue",
                "estimated_daily_spend_delta_cents": 1,
                "field": "x",
                "kind": "pauseCampaign",
                "linked_post_id": None,
                "network": "meta",
                "proposal_id": "x",
                "proposed_daily_budget_cents": 1,
                "proposed_value": "proposedValue",
                "rationale": "x",
                "target_ref": "x",
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ProposeAdChange", None, 1)


def test_ads_propose_change_throws_conflict_error() -> None:
    """Test proposeChange endpoint error response (ConflictError) with WireMock"""
    test_id = "ads.propose_change.3"
    client = get_client(test_id)
    with pytest.raises(ConflictError) as exc_info:
        client.ads.propose_change(
            input={
                "ad_account_id": "x",
                "campaign_id": None,
                "current_value": "currentValue",
                "estimated_daily_spend_delta_cents": 1,
                "field": "x",
                "kind": "pauseCampaign",
                "linked_post_id": None,
                "network": "meta",
                "proposal_id": "x",
                "proposed_daily_budget_cents": 1,
                "proposed_value": "proposedValue",
                "rationale": "x",
                "target_ref": "x",
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 409
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ProposeAdChange", None, 1)


def test_ads_propose_change_throws_unprocessable_entity_error() -> None:
    """Test proposeChange endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "ads.propose_change.4"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.ads.propose_change(
            input={
                "ad_account_id": "x",
                "campaign_id": None,
                "current_value": "currentValue",
                "estimated_daily_spend_delta_cents": 1,
                "field": "x",
                "kind": "pauseCampaign",
                "linked_post_id": None,
                "network": "meta",
                "proposal_id": "x",
                "proposed_daily_budget_cents": 1,
                "proposed_value": "proposedValue",
                "rationale": "x",
                "target_ref": "x",
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ProposeAdChange", None, 1)


def test_ads_propose_change_throws_service_unavailable_error() -> None:
    """Test proposeChange endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "ads.propose_change.5"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.ads.propose_change(
            input={
                "ad_account_id": "x",
                "campaign_id": None,
                "current_value": "currentValue",
                "estimated_daily_spend_delta_cents": 1,
                "field": "x",
                "kind": "pauseCampaign",
                "linked_post_id": None,
                "network": "meta",
                "proposal_id": "x",
                "proposed_daily_budget_cents": 1,
                "proposed_value": "proposedValue",
                "rationale": "x",
                "target_ref": "x",
                "workspace_id": "x",
            },
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/ProposeAdChange", None, 1)


def test_ads_reject_change() -> None:
    """Test rejectChange endpoint with WireMock"""
    test_id = "ads.reject_change.0"
    client = get_client(test_id)
    client.ads.reject_change(
        input={"proposal_id": "proposalId", "reason": "reason", "workspace_id": "workspaceId"},
    )
    verify_request_count(test_id, "POST", "/v1/RejectAdChange", None, 1)


def test_ads_reject_change_throws_unauthorized_error() -> None:
    """Test rejectChange endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "ads.reject_change.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.ads.reject_change(
            input={"proposal_id": "x", "reason": "reason", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RejectAdChange", None, 1)


def test_ads_reject_change_throws_forbidden_error() -> None:
    """Test rejectChange endpoint error response (ForbiddenError) with WireMock"""
    test_id = "ads.reject_change.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.ads.reject_change(
            input={"proposal_id": "x", "reason": "reason", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RejectAdChange", None, 1)


def test_ads_reject_change_throws_unprocessable_entity_error() -> None:
    """Test rejectChange endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "ads.reject_change.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.ads.reject_change(
            input={"proposal_id": "x", "reason": "reason", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RejectAdChange", None, 1)


def test_ads_reject_change_throws_service_unavailable_error() -> None:
    """Test rejectChange endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "ads.reject_change.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.ads.reject_change(
            input={"proposal_id": "x", "reason": "reason", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RejectAdChange", None, 1)


def test_ads_rollback_change() -> None:
    """Test rollbackChange endpoint with WireMock"""
    test_id = "ads.rollback_change.0"
    client = get_client(test_id)
    client.ads.rollback_change(
        command_id="cmd_rollback_prop_meta_01",
        consistency="strong",
        input={"ad_account_id": "ad_meta_northstar", "proposal_id": "prop_meta_01", "workspace_id": "ws_northstar"},
    )
    verify_request_count(test_id, "POST", "/v1/RollbackAdChange", None, 1)


def test_ads_rollback_change_throws_unauthorized_error() -> None:
    """Test rollbackChange endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "ads.rollback_change.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.ads.rollback_change(
            input={"ad_account_id": "x", "proposal_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RollbackAdChange", None, 1)


def test_ads_rollback_change_throws_forbidden_error() -> None:
    """Test rollbackChange endpoint error response (ForbiddenError) with WireMock"""
    test_id = "ads.rollback_change.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.ads.rollback_change(
            input={"ad_account_id": "x", "proposal_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RollbackAdChange", None, 1)


def test_ads_rollback_change_throws_unprocessable_entity_error() -> None:
    """Test rollbackChange endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "ads.rollback_change.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.ads.rollback_change(
            input={"ad_account_id": "x", "proposal_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RollbackAdChange", None, 1)


def test_ads_rollback_change_throws_service_unavailable_error() -> None:
    """Test rollbackChange endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "ads.rollback_change.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.ads.rollback_change(
            input={"ad_account_id": "x", "proposal_id": "x", "workspace_id": "x"},
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "POST", "/v1/RollbackAdChange", None, 1)


def test_ads_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "ads.get.0"
    client = get_client(test_id)
    client.ads.get(
        key="key",
    )
    verify_request_count(test_id, "GET", "/v1/WorkspaceAds/key", None, 1)


def test_ads_get_throws_unauthorized_error() -> None:
    """Test get endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "ads.get.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        client.ads.get(
            key="key",
        )
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceAds/key", None, 1)


def test_ads_get_throws_forbidden_error() -> None:
    """Test get endpoint error response (ForbiddenError) with WireMock"""
    test_id = "ads.get.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        client.ads.get(
            key="key",
        )
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceAds/key", None, 1)


def test_ads_get_throws_unprocessable_entity_error() -> None:
    """Test get endpoint error response (UnprocessableEntityError) with WireMock"""
    test_id = "ads.get.3"
    client = get_client(test_id)
    with pytest.raises(UnprocessableEntityError) as exc_info:
        client.ads.get(
            key="key",
        )
    assert exc_info.value.status_code == 422
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceAds/key", None, 1)


def test_ads_get_throws_service_unavailable_error() -> None:
    """Test get endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "ads.get.4"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        client.ads.get(
            key="key",
        )
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceAds/key", None, 1)


def test_ads_watch() -> None:
    """Test watch endpoint with WireMock"""
    test_id = "ads.watch.0"
    client = get_client(test_id)
    for _ in client.ads.watch(
        key="key",
    ):
        pass
    verify_request_count(test_id, "GET", "/v1/WorkspaceAds/key/watch", None, 1)


def test_ads_watch_throws_unauthorized_error() -> None:
    """Test watch endpoint error response (UnauthorizedError) with WireMock"""
    test_id = "ads.watch.1"
    client = get_client(test_id)
    with pytest.raises(UnauthorizedError) as exc_info:
        for _ in client.ads.watch(
            key="key",
        ):
            pass
    assert exc_info.value.status_code == 401
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceAds/key/watch", None, 1)


def test_ads_watch_throws_forbidden_error() -> None:
    """Test watch endpoint error response (ForbiddenError) with WireMock"""
    test_id = "ads.watch.2"
    client = get_client(test_id)
    with pytest.raises(ForbiddenError) as exc_info:
        for _ in client.ads.watch(
            key="key",
        ):
            pass
    assert exc_info.value.status_code == 403
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceAds/key/watch", None, 1)


def test_ads_watch_throws_service_unavailable_error() -> None:
    """Test watch endpoint error response (ServiceUnavailableError) with WireMock"""
    test_id = "ads.watch.3"
    client = get_client(test_id)
    with pytest.raises(ServiceUnavailableError) as exc_info:
        for _ in client.ads.watch(
            key="key",
        ):
            pass
    assert exc_info.value.status_code == 503
    assert jsonable_encoder(exc_info.value.body) == {"key": "value"}
    verify_request_count(test_id, "GET", "/v1/WorkspaceAds/key/watch", None, 1)
