from peal_social.types.get_delta_analytics_response import GetDeltaAnalyticsResponse


def _decode_bytes(value):
    """
    Recursively decodes `bytes` back to `str`, so a binary field's round-trip compares equal to
    the wire-shaped `str` it was validated from: pydantic coerces a `str` input into `bytes` for a
    `bytes`-typed field, and `model_dump_original` returns it as `bytes`, not the original `str`.
    """
    if isinstance(value, bytes):
        return value.decode("utf-8")
    if isinstance(value, dict):
        return {key: _decode_bytes(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_decode_bytes(item) for item in value]
    return value


def test_fully_populated_round_trip():
    wire = {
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
    }
    instance = GetDeltaAnalyticsResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
