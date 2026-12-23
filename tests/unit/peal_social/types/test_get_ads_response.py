from peal_social.types.get_ads_response import GetAdsResponse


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
        "accounts": {
            "key": {
                "ceiling": {
                    "currency": "test-value",
                    "dailyBudgetCapCents": 0,
                    "learningPhaseWarnDeltaPct": 1,
                    "max24hBudgetDeltaPct": 1,
                    "maxCampaignsCreatedPer24h": 0,
                    "monthlySpendCeilingCents": 0,
                },
                "committedDailyBudgetCents": 0,
                "currency": "test-value",
                "currentMonthSpendCents": 0,
                "displayName": "test-value",
                "network": "meta",
                "status": "connectedReadOnly",
            }
        },
        "proposals": {
            "key": {
                "adAccountId": "test-value",
                "approvedBy": "test-value",
                "currentValue": "test-value",
                "estimatedDailySpendDeltaCents": -9007199254740991,
                "field": "test-value",
                "kind": "pauseCampaign",
                "liveVerifiedValue": "test-value",
                "network": "meta",
                "previousValueSnapshot": "test-value",
                "proposedDailyBudgetCents": 0,
                "proposedValue": "test-value",
                "rationale": "test-value",
                "status": "pendingApproval",
                "targetRef": "test-value",
            }
        },
    }
    instance = GetAdsResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
