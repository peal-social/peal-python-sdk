from peal_social.types.organic_accounts_analytics_response import (
    OrganicAccountsAnalyticsResponse,
)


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
    }
    instance = OrganicAccountsAnalyticsResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
