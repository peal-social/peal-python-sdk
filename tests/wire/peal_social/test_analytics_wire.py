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


def test_list_account_metrics_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "data": [
                {
                    "connectionId": "test-value",
                    "deltaSeq": 0,
                    "followersCount": 0,
                    "followersDelta": -9007199254740991,
                    "impressions": 0,
                    "isFinalized": True,
                    "organizationId": "test-value",
                    "platform": "linkedin",
                    "profileId": "test-value",
                    "profileViews": 0,
                    "reach": 0,
                    "scope": "organic",
                    "snapshotDate": "test-value",
                    "syncedAt": "test-value",
                    "views": 0,
                    "websiteClicks": 0,
                }
            ],
            "pagination": {"hasMore": True, "nextCursor": "test-value"},
            "strictSeparationInvariant": "organic_and_paid_never_blended",
        },
        "application/json",
    )
    service = Peal(base_url=BASE_URL).set_access_token("test-token").analytics

    result = service.list_account_metrics(
        connection_id="test-value",
        cursor="test-value",
        limit="test-value",
        platform="test-value",
        profile_id="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/analytics/accounts"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.query.get("connectionId") == ["test-value"]
    assert captured.query.get("cursor") == ["test-value"]
    assert captured.query.get("limit") == ["test-value"]
    assert captured.query.get("platform") == ["test-value"]
    assert captured.query.get("profileId") == ["test-value"]
    assert result is not None


def test_list_paid_ad_metrics_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "data": [
                {
                    "adAccountId": "test-value",
                    "adId": "test-value",
                    "adSetId": "test-value",
                    "attributionWindow": "1d_view_7d_click",
                    "campaignId": "test-value",
                    "clicks": 0,
                    "conversionAction": "test-value",
                    "conversionValueMinorUnits": 0,
                    "conversions": 0,
                    "cpcMinorUnits": 0,
                    "cpmMinorUnits": 0,
                    "ctr": 0,
                    "currency": "test-value",
                    "day": "test-value",
                    "deltaSeq": 0,
                    "impressions": 0,
                    "isFinalized": True,
                    "linkedPostId": "test-value",
                    "nativeBoostPostRef": "test-value",
                    "network": "meta",
                    "organizationId": "test-value",
                    "profileId": "test-value",
                    "reach": 0,
                    "roas": 0,
                    "scope": "paid",
                    "spendMinorUnits": 0,
                    "syncedAt": "test-value",
                }
            ],
            "pagination": {"hasMore": True, "nextCursor": "test-value"},
            "strictSeparationInvariant": "organic_and_paid_never_blended",
        },
        "application/json",
    )
    service = Peal(base_url=BASE_URL).set_access_token("test-token").analytics

    result = service.list_paid_ad_metrics(
        ad_account_id="test-value",
        cursor="test-value",
        limit="test-value",
        network="test-value",
        profile_id="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/analytics/ads"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.query.get("adAccountId") == ["test-value"]
    assert captured.query.get("cursor") == ["test-value"]
    assert captured.query.get("limit") == ["test-value"]
    assert captured.query.get("network") == ["test-value"]
    assert captured.query.get("profileId") == ["test-value"]
    assert result is not None


def test_get_delta_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "data": {
                "cursor": "test-value",
                "hasMore": True,
                "nextCursor": "test-value",
                "organicAccounts": [
                    {
                        "connectionId": "test-value",
                        "deltaSeq": 0,
                        "followersCount": 0,
                        "followersDelta": -9007199254740991,
                        "impressions": 0,
                        "isFinalized": True,
                        "organizationId": "test-value",
                        "platform": "linkedin",
                        "profileId": "test-value",
                        "profileViews": 0,
                        "reach": 0,
                        "scope": "organic",
                        "snapshotDate": "test-value",
                        "syncedAt": "test-value",
                        "views": 0,
                        "websiteClicks": 0,
                    }
                ],
                "organicPosts": [
                    {
                        "avgWatchTimeMs": 0,
                        "clicks": 0,
                        "comments": 0,
                        "completionRate": 0,
                        "connectionId": "test-value",
                        "deltaSeq": 0,
                        "granularity": "day",
                        "impressions": 0,
                        "isFinalized": True,
                        "likes": 0,
                        "organizationId": "test-value",
                        "platform": "linkedin",
                        "platformPostId": "test-value",
                        "postId": "test-value",
                        "profileId": "test-value",
                        "quotes": 0,
                        "reach": 0,
                        "saves": 0,
                        "scope": "organic",
                        "shares": 0,
                        "snapshotDate": "test-value",
                        "syncedAt": "test-value",
                        "views": 0,
                        "watchTimeMs": 0,
                    }
                ],
                "paidAds": [
                    {
                        "adAccountId": "test-value",
                        "adId": "test-value",
                        "adSetId": "test-value",
                        "attributionWindow": "1d_view_7d_click",
                        "campaignId": "test-value",
                        "clicks": 0,
                        "conversionAction": "test-value",
                        "conversionValueMinorUnits": 0,
                        "conversions": 0,
                        "cpcMinorUnits": 0,
                        "cpmMinorUnits": 0,
                        "ctr": 0,
                        "currency": "test-value",
                        "day": "test-value",
                        "deltaSeq": 0,
                        "impressions": 0,
                        "isFinalized": True,
                        "linkedPostId": "test-value",
                        "nativeBoostPostRef": "test-value",
                        "network": "meta",
                        "organizationId": "test-value",
                        "profileId": "test-value",
                        "reach": 0,
                        "roas": 0,
                        "scope": "paid",
                        "spendMinorUnits": 0,
                        "syncedAt": "test-value",
                    }
                ],
                "paidAdsIncluded": True,
                "strictSeparationInvariant": "organic_and_paid_never_blended",
            }
        },
        "application/json",
    )
    service = Peal(base_url=BASE_URL).set_access_token("test-token").analytics

    result = service.get_delta(
        ad_account_id="test-value",
        connection_id="test-value",
        limit="test-value",
        profile_id="test-value",
        since="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/analytics/delta"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.query.get("adAccountId") == ["test-value"]
    assert captured.query.get("connectionId") == ["test-value"]
    assert captured.query.get("limit") == ["test-value"]
    assert captured.query.get("profileId") == ["test-value"]
    assert captured.query.get("since") == ["test-value"]
    assert result is not None


def test_list_post_metrics_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "backfillPending": False,
            "data": [
                {
                    "avgWatchTimeMs": 0,
                    "clicks": 0,
                    "comments": 0,
                    "completionRate": 0,
                    "connectionId": "test-value",
                    "deltaSeq": 0,
                    "granularity": "day",
                    "impressions": 0,
                    "isFinalized": True,
                    "likes": 0,
                    "organizationId": "test-value",
                    "platform": "linkedin",
                    "platformPostId": "test-value",
                    "postId": "test-value",
                    "profileId": "test-value",
                    "quotes": 0,
                    "reach": 0,
                    "saves": 0,
                    "scope": "organic",
                    "shares": 0,
                    "snapshotDate": "test-value",
                    "syncedAt": "test-value",
                    "views": 0,
                    "watchTimeMs": 0,
                }
            ],
            "pagination": {"hasMore": True, "nextCursor": "test-value"},
            "strictSeparationInvariant": "organic_and_paid_never_blended",
        },
        "application/json",
    )
    service = Peal(base_url=BASE_URL).set_access_token("test-token").analytics

    result = service.list_post_metrics(
        connection_id="test-value",
        cursor="test-value",
        limit="test-value",
        platform="test-value",
        profile_id="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/analytics/posts"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.query.get("connectionId") == ["test-value"]
    assert captured.query.get("cursor") == ["test-value"]
    assert captured.query.get("limit") == ["test-value"]
    assert captured.query.get("platform") == ["test-value"]
    assert captured.query.get("profileId") == ["test-value"]
    assert result is not None


def test_get_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "organicPosts": {
                "key": {
                    "comments": 0,
                    "impressions": 0,
                    "likes": 0,
                    "platform": "linkedin",
                    "postId": "test-value",
                    "saves": 0,
                    "shares": 0,
                    "socialAccountId": "test-value",
                    "source": "peal",
                    "syncedAt": "test-value",
                    "views": 0,
                }
            },
            "paidCampaigns": {
                "key": {
                    "adAccountId": "test-value",
                    "attributionWindow": "1d_view_7d_click",
                    "campaignId": "test-value",
                    "clicks": 0,
                    "conversionAction": "test-value",
                    "conversions": 0,
                    "currency": "test-value",
                    "impressions": 0,
                    "linkedPostId": "test-value",
                    "network": "meta",
                    "spendCents": 0,
                }
            },
        },
        "application/json",
    )
    service = Peal(base_url=BASE_URL).set_access_token("test-token").analytics

    result = service.get(
        key="test-value", stream="test-value", version=1, sig="test-value"
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/WorkspaceAnalytics/test-value"
    assert captured.headers.get("Authorization") == "Bearer test-token"
    assert captured.query.get("stream") == ["test-value"]
    assert captured.query.get("version") == ["1"]
    assert captured.query.get("sig") == ["test-value"]
    assert result is not None
