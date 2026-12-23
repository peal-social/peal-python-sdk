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
EXPECTED_REQUEST_TESTS = 7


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


def test_connect_bluesky_app_password_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "data": {
                "credentialsMode": "app_password",
                "externalAccountId": "test-value",
                "handle": "test-value",
                "id": "test-value",
                "platform": "bluesky",
                "profileId": "test-value",
                "serviceUrl": "test-value",
                "status": "active",
            }
        },
        "application/json",
    )
    service = Peal(base_url=BASE_URL).set_access_token("test-token").connections

    result = service.connect_bluesky_app_password(
        app_password="test-value",
        identifier="test-value",
        profile_id="test-value",
        service_url="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/connections/bluesky/app-password"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.json_body == {
        "appPassword": "test-value",
        "identifier": "test-value",
        "profileId": "test-value",
        "serviceUrl": "test-value",
    }
    assert result is not None


def test_connect_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "commits": [{"sig": "test-value", "stream": "test-value", "version": 1}],
            "reply": {"socialAccountId": "test-value"},
            "sig": "test-value",
            "stream": "test-value",
            "version": 1,
        },
        "application/json",
    )
    service = Peal(base_url=BASE_URL).set_access_token("test-token").connections

    result = service.connect(
        command_id="test-value",
        consistency="strong",
        input={
            "displayName": "test-value",
            "externalAccountId": "test-value",
            "handle": "test-value",
            "loginKind": "instagramLogin",
            "platform": "linkedin",
            "profileId": "test-value",
            "socialAccountId": "test-value",
            "tokenExpiresAt": "test-value",
            "vaultRef": "test-value",
            "workspaceId": "test-value",
        },
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/ConnectSocialAccount"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.json_body == {
        "commandId": "test-value",
        "consistency": "strong",
        "input": {
            "displayName": "test-value",
            "externalAccountId": "test-value",
            "handle": "test-value",
            "loginKind": "instagramLogin",
            "platform": "linkedin",
            "profileId": "test-value",
            "socialAccountId": "test-value",
            "tokenExpiresAt": "test-value",
            "vaultRef": "test-value",
            "workspaceId": "test-value",
        },
    }
    assert result is not None


def test_create_connect_link_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "commits": [{"sig": "test-value", "stream": "test-value", "version": 1}],
            "reply": {"connectLinkId": "test-value"},
            "sig": "test-value",
            "stream": "test-value",
            "version": 1,
        },
        "application/json",
    )
    service = Peal(base_url=BASE_URL).set_access_token("test-token").connections

    result = service.create_connect_link(
        command_id="test-value",
        consistency="strong",
        input={
            "allowedAdNetworks": ["meta"],
            "allowedPlatforms": ["linkedin"],
            "connectLinkId": "test-value",
            "expiresAt": "test-value",
            "label": "test-value",
            "maxUses": 1,
            "tokenDigest": "test-value",
            "workspaceId": "test-value",
        },
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/CreateConnectLink"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.json_body == {
        "commandId": "test-value",
        "consistency": "strong",
        "input": {
            "allowedAdNetworks": ["meta"],
            "allowedPlatforms": ["linkedin"],
            "connectLinkId": "test-value",
            "expiresAt": "test-value",
            "label": "test-value",
            "maxUses": 1,
            "tokenDigest": "test-value",
            "workspaceId": "test-value",
        },
    }
    assert result is not None


def test_disconnect_sends_real_wire_request(transport):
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
    service = Peal(base_url=BASE_URL).set_access_token("test-token").connections

    result = service.disconnect(
        command_id="test-value",
        consistency="strong",
        input={"socialAccountId": "test-value", "workspaceId": "test-value"},
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/DisconnectSocialAccount"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.json_body == {
        "commandId": "test-value",
        "consistency": "strong",
        "input": {"socialAccountId": "test-value", "workspaceId": "test-value"},
    }
    assert result is not None


def test_revoke_connect_link_sends_real_wire_request(transport):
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
    service = Peal(base_url=BASE_URL).set_access_token("test-token").connections

    result = service.revoke_connect_link(
        command_id="test-value",
        consistency="strong",
        input={"connectLinkId": "test-value", "workspaceId": "test-value"},
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/RevokeConnectLink"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.json_body == {
        "commandId": "test-value",
        "consistency": "strong",
        "input": {"connectLinkId": "test-value", "workspaceId": "test-value"},
    }
    assert result is not None


def test_set_x_analytics_opt_in_sends_real_wire_request(transport):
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
    service = Peal(base_url=BASE_URL).set_access_token("test-token").connections

    result = service.set_x_analytics_opt_in(
        command_id="test-value",
        consistency="strong",
        input={
            "enabled": True,
            "socialAccountId": "test-value",
            "workspaceId": "test-value",
        },
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/SetXAnalyticsOptIn"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.json_body == {
        "commandId": "test-value",
        "consistency": "strong",
        "input": {
            "enabled": True,
            "socialAccountId": "test-value",
            "workspaceId": "test-value",
        },
    }
    assert result is not None


def test_get_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "connectLinks": {
                "key": {
                    "expiresAt": "test-value",
                    "label": "test-value",
                    "maxUses": -9007199254740991,
                    "uses": -9007199254740991,
                }
            },
            "connections": {
                "key": {
                    "displayName": "test-value",
                    "handle": "test-value",
                    "loginKind": "instagramLogin",
                    "platform": "linkedin",
                    "profileId": "test-value",
                    "status": "active",
                    "tokenExpiresAt": "test-value",
                    "xAnalyticsOptIn": True,
                }
            },
        },
        "application/json",
    )
    service = Peal(base_url=BASE_URL).set_access_token("test-token").connections

    result = service.get(
        key="test-value", stream="test-value", version=1, sig="test-value"
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/WorkspaceConnections/test-value"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.query.get("stream") == ["test-value"]
    assert captured.query.get("version") == ["1"]
    assert captured.query.get("sig") == ["test-value"]
    assert result is not None
