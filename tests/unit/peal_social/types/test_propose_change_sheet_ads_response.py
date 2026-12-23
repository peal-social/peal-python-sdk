from peal_social.types.propose_change_sheet_ads_response import (
    ProposeChangeSheetAdsResponse,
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
            "adAccountId": "test-value",
            "approvedBy": "test-value",
            "budgetDeltaPct": 1,
            "createdAt": "test-value",
            "currency": "test-value",
            "currentValue": "test-value",
            "field": "test-value",
            "id": "test-value",
            "kind": "pauseCampaign",
            "learningPhaseWarning": True,
            "network": "meta",
            "proposedBy": "test-value",
            "proposedByKind": "member",
            "proposedValue": "test-value",
            "rationale": "test-value",
            "status": "pendingApproval",
            "targetRef": "test-value",
        }
    }
    instance = ProposeChangeSheetAdsResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
