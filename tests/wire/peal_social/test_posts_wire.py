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
EXPECTED_REQUEST_TESTS = 9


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


def test_cancel_sends_real_wire_request(transport):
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
    service = Peal(base_url=BASE_URL).set_access_token("test-token").posts

    result = service.cancel(
        command_id="test-value",
        consistency="strong",
        input={"postId": "test-value", "workspaceId": "test-value"},
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/CancelPost"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.json_body == {
        "commandId": "test-value",
        "consistency": "strong",
        "input": {"postId": "test-value", "workspaceId": "test-value"},
    }
    assert result is not None


def test_create_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "commits": [{"sig": "test-value", "stream": "test-value", "version": 1}],
            "reply": {"postId": "test-value"},
            "sig": "test-value",
            "stream": "test-value",
            "version": 1,
        },
        "application/json",
    )
    service = Peal(base_url=BASE_URL).set_access_token("test-token").posts

    result = service.create(
        command_id="test-value",
        consistency="strong",
        input={
            "idempotencyKey": "test-value",
            "parts": [
                {
                    "altTextByMediaId": {"key": "test-value"},
                    "mediaIds": ["test-value"],
                    "text": "test-value",
                }
            ],
            "postId": "test-value",
            "targets": [
                {
                    "firstComment": "test-value",
                    "options": {
                        "disableReshare": True,
                        "documentTitle": "test-value",
                        "linkDescription": "test-value",
                        "linkTitle": "test-value",
                        "linkUrl": "test-value",
                        "platform": {},
                    },
                    "overrideParts": [
                        {
                            "altTextByMediaId": {"key": "test-value"},
                            "mediaIds": ["test-value"],
                            "text": "test-value",
                        }
                    ],
                    "platform": "linkedin",
                    "socialAccountId": "test-value",
                    "targetId": "test-value",
                }
            ],
            "title": "test-value",
            "workspaceId": "test-value",
        },
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/CreatePost"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.json_body == {
        "commandId": "test-value",
        "consistency": "strong",
        "input": {
            "idempotencyKey": "test-value",
            "parts": [
                {
                    "altTextByMediaId": {"key": "test-value"},
                    "mediaIds": ["test-value"],
                    "text": "test-value",
                }
            ],
            "postId": "test-value",
            "targets": [
                {
                    "firstComment": "test-value",
                    "options": {
                        "disableReshare": True,
                        "documentTitle": "test-value",
                        "linkDescription": "test-value",
                        "linkTitle": "test-value",
                        "linkUrl": "test-value",
                        "platform": {},
                    },
                    "overrideParts": [
                        {
                            "altTextByMediaId": {"key": "test-value"},
                            "mediaIds": ["test-value"],
                            "text": "test-value",
                        }
                    ],
                    "platform": "linkedin",
                    "socialAccountId": "test-value",
                    "targetId": "test-value",
                }
            ],
            "title": "test-value",
            "workspaceId": "test-value",
        },
    }
    assert result is not None


def test_retry_target_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "data": {
                "postId": "test-value",
                "status": "queued",
                "targetId": "test-value",
            }
        },
        "application/json",
    )
    service = Peal(base_url=BASE_URL).set_access_token("test-token").posts

    result = service.retry_target(post_id="test-value", target_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/posts/test-value/targets/test-value/retry"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert result is not None


def test_validate_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "data": {
                "issues": [
                    {
                        "code": "test-value",
                        "message": "test-value",
                        "partIndex": -9007199254740991,
                        "platform": "linkedin",
                        "targetId": "test-value",
                    }
                ],
                "valid": True,
                "warnings": [
                    {
                        "code": "test-value",
                        "message": "test-value",
                        "partIndex": -9007199254740991,
                        "platform": "linkedin",
                        "targetId": "test-value",
                    }
                ],
            }
        },
        "application/json",
    )
    service = Peal(base_url=BASE_URL).set_access_token("test-token").posts

    result = service.validate(
        parts=[
            {
                "media": [
                    {
                        "altText": "test-value",
                        "byteSize": 9007199254740991,
                        "contentType": "image/gif",
                        "durationMs": 0,
                        "height": 9007199254740991,
                        "width": 9007199254740991,
                    }
                ],
                "text": "test-value",
            }
        ],
        targets=[
            {
                "options": {
                    "disableReshare": True,
                    "documentTitle": "test-value",
                    "linkDescription": "test-value",
                    "linkTitle": "test-value",
                    "linkUrl": "test-value",
                    "platform": {},
                },
                "platform": "linkedin",
                "targetId": "test-value",
            }
        ],
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/posts/validate"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.json_body == {
        "parts": [
            {
                "media": [
                    {
                        "altText": "test-value",
                        "byteSize": 9007199254740991,
                        "contentType": "image/gif",
                        "durationMs": 0,
                        "height": 9007199254740991,
                        "width": 9007199254740991,
                    }
                ],
                "text": "test-value",
            }
        ],
        "targets": [
            {
                "options": {
                    "disableReshare": True,
                    "documentTitle": "test-value",
                    "linkDescription": "test-value",
                    "linkTitle": "test-value",
                    "linkUrl": "test-value",
                    "platform": {},
                },
                "platform": "linkedin",
                "targetId": "test-value",
            }
        ],
    }
    assert result is not None


def test_review_sends_real_wire_request(transport):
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
    service = Peal(base_url=BASE_URL).set_access_token("test-token").posts

    result = service.review(
        command_id="test-value",
        consistency="strong",
        input={
            "comment": "test-value",
            "decision": "approved",
            "postId": "test-value",
            "reviewerName": "test-value",
            "workspaceId": "test-value",
        },
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/ReviewPost"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.json_body == {
        "commandId": "test-value",
        "consistency": "strong",
        "input": {
            "comment": "test-value",
            "decision": "approved",
            "postId": "test-value",
            "reviewerName": "test-value",
            "workspaceId": "test-value",
        },
    }
    assert result is not None


def test_schedule_sends_real_wire_request(transport):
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
    service = Peal(base_url=BASE_URL).set_access_token("test-token").posts

    result = service.schedule(
        command_id="test-value",
        consistency="strong",
        input={
            "postId": "test-value",
            "scheduledAt": "test-value",
            "timeZone": "test-value",
            "workspaceId": "test-value",
        },
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/SchedulePost"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.json_body == {
        "commandId": "test-value",
        "consistency": "strong",
        "input": {
            "postId": "test-value",
            "scheduledAt": "test-value",
            "timeZone": "test-value",
            "workspaceId": "test-value",
        },
    }
    assert result is not None


def test_submit_for_review_sends_real_wire_request(transport):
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
    service = Peal(base_url=BASE_URL).set_access_token("test-token").posts

    result = service.submit_for_review(
        command_id="test-value",
        consistency="strong",
        input={"postId": "test-value", "workspaceId": "test-value"},
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/SubmitPostForReview"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.json_body == {
        "commandId": "test-value",
        "consistency": "strong",
        "input": {"postId": "test-value", "workspaceId": "test-value"},
    }
    assert result is not None


def test_update_sends_real_wire_request(transport):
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
    service = Peal(base_url=BASE_URL).set_access_token("test-token").posts

    result = service.update(
        command_id="test-value",
        consistency="strong",
        input={
            "parts": [
                {
                    "altTextByMediaId": {"key": "test-value"},
                    "mediaIds": ["test-value"],
                    "text": "test-value",
                }
            ],
            "postId": "test-value",
            "targets": [
                {
                    "firstComment": "test-value",
                    "options": {
                        "disableReshare": True,
                        "documentTitle": "test-value",
                        "linkDescription": "test-value",
                        "linkTitle": "test-value",
                        "linkUrl": "test-value",
                        "platform": {},
                    },
                    "overrideParts": [
                        {
                            "altTextByMediaId": {"key": "test-value"},
                            "mediaIds": ["test-value"],
                            "text": "test-value",
                        }
                    ],
                    "platform": "linkedin",
                    "socialAccountId": "test-value",
                    "targetId": "test-value",
                }
            ],
            "title": "test-value",
            "workspaceId": "test-value",
        },
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/UpdatePost"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.json_body == {
        "commandId": "test-value",
        "consistency": "strong",
        "input": {
            "parts": [
                {
                    "altTextByMediaId": {"key": "test-value"},
                    "mediaIds": ["test-value"],
                    "text": "test-value",
                }
            ],
            "postId": "test-value",
            "targets": [
                {
                    "firstComment": "test-value",
                    "options": {
                        "disableReshare": True,
                        "documentTitle": "test-value",
                        "linkDescription": "test-value",
                        "linkTitle": "test-value",
                        "linkUrl": "test-value",
                        "platform": {},
                    },
                    "overrideParts": [
                        {
                            "altTextByMediaId": {"key": "test-value"},
                            "mediaIds": ["test-value"],
                            "text": "test-value",
                        }
                    ],
                    "platform": "linkedin",
                    "socialAccountId": "test-value",
                    "targetId": "test-value",
                }
            ],
            "title": "test-value",
            "workspaceId": "test-value",
        },
    }
    assert result is not None


def test_get_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "posts": {
                "key": {
                    "partCount": -9007199254740991,
                    "parts": [
                        {
                            "altTextByMediaId": {"key": "test-value"},
                            "mediaIds": ["test-value"],
                            "text": "test-value",
                        }
                    ],
                    "previewText": "test-value",
                    "publishedAt": "test-value",
                    "scheduledAt": "test-value",
                    "status": "draft",
                    "targetCount": -9007199254740991,
                    "targets": [
                        {
                            "firstComment": "test-value",
                            "platform": "linkedin",
                            "socialAccountId": "test-value",
                            "targetId": "test-value",
                        }
                    ],
                    "timeZone": "test-value",
                    "title": "test-value",
                }
            }
        },
        "application/json",
    )
    service = Peal(base_url=BASE_URL).set_access_token("test-token").posts

    result = service.get(
        key="test-value", stream="test-value", version=1, sig="test-value"
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/WorkspacePosts/test-value"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.query.get("stream") == ["test-value"]
    assert captured.query.get("version") == ["1"]
    assert captured.query.get("sig") == ["test-value"]
    assert result is not None
