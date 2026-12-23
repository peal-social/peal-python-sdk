from peal_social.types.update_ad_account_safety_request import (
    UpdateAdAccountSafetyRequest,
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
        "currency": "test-value",
        "dailyBudgetCapMinorUnits": 0,
        "enableWrites": True,
        "learningPhaseWarnDeltaPct": 1,
        "max24hBudgetDeltaPct": 1,
        "maxCampaignsCreatedPer24h": 0,
        "monthlySpendCeilingMinorUnits": 0,
    }
    instance = UpdateAdAccountSafetyRequest.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
