from peal_social.types.paid_ads_analytics_response import PaidAdsAnalyticsResponse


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
    }
    instance = PaidAdsAnalyticsResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
