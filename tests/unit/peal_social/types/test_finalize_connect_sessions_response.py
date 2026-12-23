from peal_social.types.finalize_connect_sessions_response import (
    FinalizeConnectSessionsResponse,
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
        "data": {
            "candidates": [
                {
                    "displayName": "test-value",
                    "externalAccountId": "test-value",
                    "handle": "test-value",
                }
            ],
            "connectUrl": "test-value",
            "createdAt": "test-value",
            "credentialsMode": "managed_oauth",
            "expiresAt": "test-value",
            "headless": True,
            "id": "test-value",
            "platform": "linkedin",
            "profileId": "test-value",
            "redirectUrl": "test-value",
            "scopes": ["test-value"],
            "selectedAccountIds": ["test-value"],
            "status": "pending",
            "updatedAt": "test-value",
        }
    }
    instance = FinalizeConnectSessionsResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
