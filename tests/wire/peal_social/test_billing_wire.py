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
EXPECTED_REQUEST_TESTS = 5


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


def test_cancel_subscription_sends_real_wire_request(transport):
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
    service = Peal(base_url=BASE_URL).set_access_token("test-token").billing

    result = service.cancel_subscription(
        command_id="test-value",
        consistency="strong",
        input={"cancelImmediately": True, "workspaceId": "test-value"},
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/CancelSubscription"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.json_body == {
        "commandId": "test-value",
        "consistency": "strong",
        "input": {"cancelImmediately": True, "workspaceId": "test-value"},
    }
    assert result is not None


def test_configure_x_guardrail_sends_real_wire_request(transport):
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
    service = Peal(base_url=BASE_URL).set_access_token("test-token").billing

    result = service.configure_x_guardrail(
        command_id="test-value",
        consistency="strong",
        input={
            "mode": "includedAllowance",
            "monthlyCapCents": 0,
            "workspaceId": "test-value",
        },
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/ConfigureXGuardrail"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.json_body == {
        "commandId": "test-value",
        "consistency": "strong",
        "input": {
            "mode": "includedAllowance",
            "monthlyCapCents": 0,
            "workspaceId": "test-value",
        },
    }
    assert result is not None


def test_remove_payment_method_sends_real_wire_request(transport):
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
    service = Peal(base_url=BASE_URL).set_access_token("test-token").billing

    result = service.remove_payment_method(
        command_id="test-value",
        consistency="strong",
        input={"workspaceId": "test-value"},
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/RemovePaymentMethod"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.json_body == {
        "commandId": "test-value",
        "consistency": "strong",
        "input": {"workspaceId": "test-value"},
    }
    assert result is not None


def test_get_usage_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "data": {
                "accountsConnected": 0,
                "dlqCount": 0,
                "planTier": "test-value",
                "postsPublishedThisMonth": 0,
                "profilesCount": 0,
                "webhookEndpointsActive": 0,
                "workspaceId": "test-value",
            }
        },
        "application/json",
    )
    service = Peal(base_url=BASE_URL).set_access_token("test-token").billing

    result = service.get_usage()

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/usage"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert result is not None


def test_get_entitlements_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "billingEnabled": True,
            "byoXAppConfigured": True,
            "cancelAtPeriodEnd": True,
            "closed": True,
            "hasPaymentMethod": True,
            "tier": "free",
            "usageMonth": "test-value",
            "xBillingMode": "includedAllowance",
            "xMonthSpendCents": 0,
            "xMonthlyCapCents": 0,
            "xStandardPostsUsed": 0,
        },
        "application/json",
    )
    service = Peal(base_url=BASE_URL).set_access_token("test-token").billing

    result = service.get_entitlements(
        key="test-value", stream="test-value", version=1, sig="test-value"
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/WorkspaceEntitlements/test-value"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.query.get("stream") == ["test-value"]
    assert captured.query.get("version") == ["1"]
    assert captured.query.get("sig") == ["test-value"]
    assert result is not None
