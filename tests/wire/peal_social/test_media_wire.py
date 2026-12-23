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
EXPECTED_REQUEST_TESTS = 8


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


def test_delete_sends_real_wire_request(transport):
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
    service = Peal(base_url=BASE_URL).set_access_token("test-token").media

    result = service.delete(
        command_id="test-value",
        consistency="strong",
        input={"mediaId": "test-value", "workspaceId": "test-value"},
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/DeleteMediaAsset"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.json_body == {
        "commandId": "test-value",
        "consistency": "strong",
        "input": {"mediaId": "test-value", "workspaceId": "test-value"},
    }
    assert result is not None


def test_mark_ready_sends_real_wire_request(transport):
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
    service = Peal(base_url=BASE_URL).set_access_token("test-token").media

    result = service.mark_ready(
        command_id="test-value",
        consistency="strong",
        input={
            "byteSize": 0,
            "durationMs": 0,
            "height": 0,
            "mediaId": "test-value",
            "sha256": "test-value",
            "width": 0,
            "workspaceId": "test-value",
        },
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/MarkMediaReady"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.json_body == {
        "commandId": "test-value",
        "consistency": "strong",
        "input": {
            "byteSize": 0,
            "durationMs": 0,
            "height": 0,
            "mediaId": "test-value",
            "sha256": "test-value",
            "width": 0,
            "workspaceId": "test-value",
        },
    }
    assert result is not None


def test_from_url_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "data": {
                "mediaId": "test-value",
                "objectKey": "test-value",
                "publicUrl": "test-value",
                "status": "ready",
            }
        },
        "application/json",
    )
    service = Peal(base_url=BASE_URL).set_access_token("test-token").media

    result = service.from_url(
        file_name="test-value",
        mime_type="image/gif",
        profile_id="test-value",
        source_url="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/media/from-url"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.json_body == {
        "fileName": "test-value",
        "mimeType": "image/gif",
        "profileId": "test-value",
        "sourceUrl": "test-value",
    }
    assert result is not None


def test_initiate_upload_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "data": {
                "bucket": "test-value",
                "expiresInSeconds": -9007199254740991,
                "headers": {"key": "test-value"},
                "mediaId": "test-value",
                "objectKey": "test-value",
                "partSizeBytes": -9007199254740991,
                "parts": [{"partNumber": -9007199254740991, "uploadUrl": "test-value"}],
                "publicUrl": "test-value",
                "uploadId": "test-value",
                "uploadMode": "single_put",
                "uploadUrl": "test-value",
                "zeroRecompression": True,
            }
        },
        "application/json",
    )
    service = Peal(base_url=BASE_URL).set_access_token("test-token").media

    result = service.initiate_upload(
        byte_size=9007199254740991,
        file_name="test-value",
        mime_type="image/gif",
        multipart=True,
        part_size_bytes=5242880,
        profile_id="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/media/uploads"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.json_body == {
        "byteSize": 9007199254740991,
        "fileName": "test-value",
        "mimeType": "image/gif",
        "multipart": True,
        "partSizeBytes": 5242880,
        "profileId": "test-value",
    }
    assert result is not None


def test_abort_upload_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "data": {
                "mediaId": "test-value",
                "objectKey": "test-value",
                "publicUrl": "test-value",
                "status": "ready",
            }
        },
        "application/json",
    )
    service = Peal(base_url=BASE_URL).set_access_token("test-token").media

    result = service.abort_upload(media_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "DELETE"
    assert captured.path == "/v1/media/uploads/test-value"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert result is not None


def test_complete_upload_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "data": {
                "mediaId": "test-value",
                "objectKey": "test-value",
                "publicUrl": "test-value",
                "status": "ready",
            }
        },
        "application/json",
    )
    service = Peal(base_url=BASE_URL).set_access_token("test-token").media

    result = service.complete_upload(
        media_id="test-value",
        parts=[{"etag": "test-value", "partNumber": 1}],
        sha256="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/media/uploads/test-value/complete"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.json_body == {
        "parts": [{"etag": "test-value", "partNumber": 1}],
        "sha256": "test-value",
    }
    assert result is not None


def test_resign_upload_parts_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "data": {
                "parts": [{"partNumber": -9007199254740991, "uploadUrl": "test-value"}]
            }
        },
        "application/json",
    )
    service = Peal(base_url=BASE_URL).set_access_token("test-token").media

    result = service.resign_upload_parts(media_id="test-value", part_numbers=[1])

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/media/uploads/test-value/parts/resign"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.json_body == {"partNumbers": [1]}
    assert result is not None


def test_reserve_upload_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "commits": [{"sig": "test-value", "stream": "test-value", "version": 1}],
            "reply": {"mediaId": "test-value"},
            "sig": "test-value",
            "stream": "test-value",
            "version": 1,
        },
        "application/json",
    )
    service = Peal(base_url=BASE_URL).set_access_token("test-token").media

    result = service.reserve_upload(
        command_id="test-value",
        consistency="strong",
        input={
            "byteSize": 0,
            "contentType": "image/gif",
            "fileName": "test-value",
            "mediaId": "test-value",
            "storageKey": "test-value",
            "uploadId": "test-value",
            "workspaceId": "test-value",
        },
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/ReserveMediaUpload"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.json_body == {
        "commandId": "test-value",
        "consistency": "strong",
        "input": {
            "byteSize": 0,
            "contentType": "image/gif",
            "fileName": "test-value",
            "mediaId": "test-value",
            "storageKey": "test-value",
            "uploadId": "test-value",
            "workspaceId": "test-value",
        },
    }
    assert result is not None
