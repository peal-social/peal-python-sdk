import json
from urllib.parse import parse_qs, urlparse

import pytest
import requests

import peal_social.net.request_chain.handlers.http_handler as http_handler_module
from peal_social.client import Peal

BASE_URL = "https://wire-test.example.com"

# Every request-shape test in this module, asserted against the collected count below. pytest
# silently skips a file or function whose name does not match its collection globs, so a green
# run proves nothing on its own -- this makes a dropped test fail the suite instead.
EXPECTED_REQUEST_TESTS = 10


class CapturedRequest:
    """A single outbound request, as the SDK actually serialized it for `requests`."""

    def __init__(self, method, url, kwargs):
        self.method = method
        self.url = url
        self.headers = kwargs.get("headers") or {}
        self.json_body = kwargs.get("json")
        self.data = kwargs.get("data")

    @property
    def path(self):
        return urlparse(self.url).path

    @property
    def query(self):
        return parse_qs(urlparse(self.url).query)

    @property
    def cookie_header(self):
        return self.headers.get("Cookie", "")


class _Transport:
    """Stands in for `requests.request`, recording the call and returning a canned response."""

    def __init__(self, status, body, media_type):
        self._status = status
        self._body = body
        self._media_type = media_type
        self.captured = []

    def __call__(self, method, url, **kwargs):
        self.captured.append(CapturedRequest(method, url, kwargs))
        response = requests.Response()
        response.status_code = self._status
        response.url = url
        response.headers["Content-Type"] = self._media_type
        response._content = (
            json.dumps(self._body).encode("utf-8") if self._body is not None else b""
        )
        return response


@pytest.fixture
def transport(monkeypatch):
    def _install(status, body, media_type="application/json"):
        stub = _Transport(status, body, media_type)
        monkeypatch.setattr(http_handler_module.requests, "request", stub)
        return stub

    return _install


def test_collects_every_generated_request_test(request):
    """
    Guards against pytest silently dropping a generated test from this module.

    Counts what pytest actually COLLECTED from this file, via the session, rather than what the
    module defines: scanning `globals()` would still pass if `python_functions` stopped matching
    these names, since the functions would remain defined either way.
    """
    collected = [
        item
        for item in request.session.items
        if item.nodeid.startswith(
            f"{request.node.fspath.relto(request.config.rootdir)}::"
        )
        and item.name.endswith("_sends_real_wire_request")
    ]
    assert len(collected) == EXPECTED_REQUEST_TESTS


def test_propose_change_sheet_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "data": {
                "adAccountId": "test-value",
                "approvedBy": "test-value",
                "budgetDeltaPct": 1,
                "createdAt": "test-value",
                "currency": "test-value",
                "currentValue": "test-value",
                "field": "test-value",
                "id": "test-value",
                "kind": "pauseCampaign",
                "learningPhaseWarning": True,
                "network": "meta",
                "proposedBy": "test-value",
                "proposedByKind": "member",
                "proposedValue": "test-value",
                "rationale": "test-value",
                "status": "pendingApproval",
                "targetRef": "test-value",
            }
        },
        "application/json",
    )
    service = Peal(base_url=BASE_URL).set_access_token("test-token").ads

    result = service.propose_change_sheet(
        ad_account_id="test-value",
        currency="test-value",
        current_daily_budget_minor_units=0,
        current_value="test-value",
        field="test-value",
        kind="pauseCampaign",
        network="meta",
        proposed_daily_budget_minor_units=0,
        proposed_value="test-value",
        rationale="test-value",
        target_ref="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/ads/change-sheets"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.json_body == {
        "adAccountId": "test-value",
        "currency": "test-value",
        "currentDailyBudgetMinorUnits": 0,
        "currentValue": "test-value",
        "field": "test-value",
        "kind": "pauseCampaign",
        "network": "meta",
        "proposedDailyBudgetMinorUnits": 0,
        "proposedValue": "test-value",
        "rationale": "test-value",
        "targetRef": "test-value",
    }
    assert result is not None


def test_get_change_sheet_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "data": {
                "adAccountId": "test-value",
                "approvedBy": "test-value",
                "budgetDeltaPct": 1,
                "createdAt": "test-value",
                "currency": "test-value",
                "currentValue": "test-value",
                "field": "test-value",
                "id": "test-value",
                "kind": "pauseCampaign",
                "learningPhaseWarning": True,
                "network": "meta",
                "proposedBy": "test-value",
                "proposedByKind": "member",
                "proposedValue": "test-value",
                "rationale": "test-value",
                "status": "pendingApproval",
                "targetRef": "test-value",
            }
        },
        "application/json",
    )
    service = Peal(base_url=BASE_URL).set_access_token("test-token").ads

    result = service.get_change_sheet(change_sheet_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/ads/change-sheets/test-value"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert result is not None


def test_approve_change_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "commits": [{"sig": "test-value", "stream": "test-value", "version": 1}],
            "reply": {},
            "sig": "test-value",
            "stream": "test-value",
            "version": 1,
        },
        "application/json",
    )
    service = Peal(base_url=BASE_URL).set_access_token("test-token").ads

    result = service.approve_change(
        command_id="test-value",
        consistency="strong",
        input={
            "adAccountId": "test-value",
            "proposalId": "test-value",
            "remainingDaysInMonth": 1,
            "workspaceId": "test-value",
        },
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/ApproveAdChange"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.json_body == {
        "commandId": "test-value",
        "consistency": "strong",
        "input": {
            "adAccountId": "test-value",
            "proposalId": "test-value",
            "remainingDaysInMonth": 1,
            "workspaceId": "test-value",
        },
    }
    assert result is not None


def test_configure_writes_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "commits": [{"sig": "test-value", "stream": "test-value", "version": 1}],
            "reply": {},
            "sig": "test-value",
            "stream": "test-value",
            "version": 1,
        },
        "application/json",
    )
    service = Peal(base_url=BASE_URL).set_access_token("test-token").ads

    result = service.configure_writes(
        command_id="test-value",
        consistency="strong",
        input={
            "adAccountId": "test-value",
            "currency": "test-value",
            "dailyBudgetCapCents": 0,
            "enableWrites": True,
            "monthlySpendCeilingCents": 0,
            "workspaceId": "test-value",
        },
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/ConfigureAdAccountWrites"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.json_body == {
        "commandId": "test-value",
        "consistency": "strong",
        "input": {
            "adAccountId": "test-value",
            "currency": "test-value",
            "dailyBudgetCapCents": 0,
            "enableWrites": True,
            "monthlySpendCeilingCents": 0,
            "workspaceId": "test-value",
        },
    }
    assert result is not None


def test_connect_account_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "commits": [{"sig": "test-value", "stream": "test-value", "version": 1}],
            "reply": {"adAccountId": "test-value"},
            "sig": "test-value",
            "stream": "test-value",
            "version": 1,
        },
        "application/json",
    )
    service = Peal(base_url=BASE_URL).set_access_token("test-token").ads

    result = service.connect_account(
        command_id="test-value",
        consistency="strong",
        input={
            "adAccountId": "test-value",
            "currency": "test-value",
            "defaultAttributionWindow": "1d_view_7d_click",
            "displayName": "test-value",
            "externalAccountId": "test-value",
            "network": "meta",
            "vaultRef": "test-value",
            "workspaceId": "test-value",
        },
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/ConnectAdAccount"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.json_body == {
        "commandId": "test-value",
        "consistency": "strong",
        "input": {
            "adAccountId": "test-value",
            "currency": "test-value",
            "defaultAttributionWindow": "1d_view_7d_click",
            "displayName": "test-value",
            "externalAccountId": "test-value",
            "network": "meta",
            "vaultRef": "test-value",
            "workspaceId": "test-value",
        },
    }
    assert result is not None


def test_disconnect_account_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "commits": [{"sig": "test-value", "stream": "test-value", "version": 1}],
            "reply": {},
            "sig": "test-value",
            "stream": "test-value",
            "version": 1,
        },
        "application/json",
    )
    service = Peal(base_url=BASE_URL).set_access_token("test-token").ads

    result = service.disconnect_account(
        command_id="test-value",
        consistency="strong",
        input={"adAccountId": "test-value", "workspaceId": "test-value"},
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/DisconnectAdAccount"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.json_body == {
        "commandId": "test-value",
        "consistency": "strong",
        "input": {"adAccountId": "test-value", "workspaceId": "test-value"},
    }
    assert result is not None


def test_propose_change_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "commits": [{"sig": "test-value", "stream": "test-value", "version": 1}],
            "reply": {"proposalId": "test-value"},
            "sig": "test-value",
            "stream": "test-value",
            "version": 1,
        },
        "application/json",
    )
    service = Peal(base_url=BASE_URL).set_access_token("test-token").ads

    result = service.propose_change(
        command_id="test-value",
        consistency="strong",
        input={
            "adAccountId": "test-value",
            "campaignId": "test-value",
            "currentValue": "test-value",
            "estimatedDailySpendDeltaCents": -9007199254740991,
            "field": "test-value",
            "kind": "pauseCampaign",
            "linkedPostId": "test-value",
            "network": "meta",
            "proposalId": "test-value",
            "proposedDailyBudgetCents": 0,
            "proposedValue": "test-value",
            "rationale": "test-value",
            "targetRef": "test-value",
            "workspaceId": "test-value",
        },
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/ProposeAdChange"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.json_body == {
        "commandId": "test-value",
        "consistency": "strong",
        "input": {
            "adAccountId": "test-value",
            "campaignId": "test-value",
            "currentValue": "test-value",
            "estimatedDailySpendDeltaCents": -9007199254740991,
            "field": "test-value",
            "kind": "pauseCampaign",
            "linkedPostId": "test-value",
            "network": "meta",
            "proposalId": "test-value",
            "proposedDailyBudgetCents": 0,
            "proposedValue": "test-value",
            "rationale": "test-value",
            "targetRef": "test-value",
            "workspaceId": "test-value",
        },
    }
    assert result is not None


def test_reject_change_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "commits": [{"sig": "test-value", "stream": "test-value", "version": 1}],
            "reply": {},
            "sig": "test-value",
            "stream": "test-value",
            "version": 1,
        },
        "application/json",
    )
    service = Peal(base_url=BASE_URL).set_access_token("test-token").ads

    result = service.reject_change(
        command_id="test-value",
        consistency="strong",
        input={
            "proposalId": "test-value",
            "reason": "test-value",
            "workspaceId": "test-value",
        },
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/RejectAdChange"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.json_body == {
        "commandId": "test-value",
        "consistency": "strong",
        "input": {
            "proposalId": "test-value",
            "reason": "test-value",
            "workspaceId": "test-value",
        },
    }
    assert result is not None


def test_rollback_change_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "commits": [{"sig": "test-value", "stream": "test-value", "version": 1}],
            "reply": {},
            "sig": "test-value",
            "stream": "test-value",
            "version": 1,
        },
        "application/json",
    )
    service = Peal(base_url=BASE_URL).set_access_token("test-token").ads

    result = service.rollback_change(
        command_id="test-value",
        consistency="strong",
        input={"proposalId": "test-value", "workspaceId": "test-value"},
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/RollbackAdChange"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.json_body == {
        "commandId": "test-value",
        "consistency": "strong",
        "input": {"proposalId": "test-value", "workspaceId": "test-value"},
    }
    assert result is not None


def test_get_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "accounts": {
                "key": {
                    "ceiling": {
                        "currency": "test-value",
                        "dailyBudgetCapCents": 0,
                        "learningPhaseWarnDeltaPct": 1,
                        "max24hBudgetDeltaPct": 1,
                        "maxCampaignsCreatedPer24h": 0,
                        "monthlySpendCeilingCents": 0,
                    },
                    "committedDailyBudgetCents": 0,
                    "currency": "test-value",
                    "currentMonthSpendCents": 0,
                    "displayName": "test-value",
                    "network": "meta",
                    "status": "connectedReadOnly",
                }
            },
            "proposals": {
                "key": {
                    "adAccountId": "test-value",
                    "approvedBy": "test-value",
                    "currentValue": "test-value",
                    "estimatedDailySpendDeltaCents": -9007199254740991,
                    "field": "test-value",
                    "kind": "pauseCampaign",
                    "liveVerifiedValue": "test-value",
                    "network": "meta",
                    "previousValueSnapshot": "test-value",
                    "proposedDailyBudgetCents": 0,
                    "proposedValue": "test-value",
                    "rationale": "test-value",
                    "status": "pendingApproval",
                    "targetRef": "test-value",
                }
            },
        },
        "application/json",
    )
    service = Peal(base_url=BASE_URL).set_access_token("test-token").ads

    result = service.get(
        key="test-value", stream="test-value", version=1, sig="test-value"
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/WorkspaceAds/test-value"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.query.get("stream") == ["test-value"]
    assert captured.query.get("version") == ["1"]
    assert captured.query.get("sig") == ["test-value"]
    assert result is not None
