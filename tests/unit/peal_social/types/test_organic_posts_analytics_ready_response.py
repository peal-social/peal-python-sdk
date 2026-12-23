from peal_social.types.organic_posts_analytics_ready_response import (
    OrganicPostsAnalyticsReadyResponse,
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
    }
    instance = OrganicPostsAnalyticsReadyResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
