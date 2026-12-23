from peal_social.types.get_connections_response import GetConnectionsResponse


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
    }
    instance = GetConnectionsResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
