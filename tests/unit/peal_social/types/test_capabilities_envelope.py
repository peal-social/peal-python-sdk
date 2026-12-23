from peal_social.types.capabilities_envelope import CapabilitiesEnvelope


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
            "ads": {
                "google": {
                    "apiVersion": "test-value",
                    "developerTokenRequired": True,
                    "flagState": "ga_cloud",
                    "nativeDryRun": True,
                    "pausedByDefault": True,
                    "reason": "test-value",
                },
                "meta": {
                    "apiVersion": "test-value",
                    "developerTokenRequired": True,
                    "flagState": "ga_cloud",
                    "nativeDryRun": True,
                    "pausedByDefault": True,
                    "reason": "test-value",
                },
                "tiktok": {
                    "apiVersion": "test-value",
                    "developerTokenRequired": True,
                    "flagState": "ga_cloud",
                    "nativeDryRun": True,
                    "pausedByDefault": True,
                    "reason": "test-value",
                },
                "x": {
                    "apiVersion": "test-value",
                    "developerTokenRequired": True,
                    "flagState": "ga_cloud",
                    "nativeDryRun": True,
                    "pausedByDefault": True,
                    "reason": "test-value",
                },
            },
            "mode": "cloud",
            "posthogConfigured": True,
            "selfHostFailOpenApplied": True,
            "social": {
                "bluesky": {
                    "analyticsOptInDefault": True,
                    "apiVersion": "test-value",
                    "credentialsModesSupported": ["managed_oauth"],
                    "flagState": "ga_cloud",
                    "requiresHumanApprovalOnApiPublish": True,
                },
                "facebook": {
                    "analyticsOptInDefault": True,
                    "apiVersion": "test-value",
                    "credentialsModesSupported": ["managed_oauth"],
                    "flagState": "ga_cloud",
                    "requiresHumanApprovalOnApiPublish": True,
                },
                "instagram": {
                    "analyticsOptInDefault": True,
                    "apiVersion": "test-value",
                    "credentialsModesSupported": ["managed_oauth"],
                    "flagState": "ga_cloud",
                    "requiresHumanApprovalOnApiPublish": True,
                },
                "linkedin": {
                    "analyticsOptInDefault": True,
                    "apiVersion": "test-value",
                    "credentialsModesSupported": ["managed_oauth"],
                    "flagState": "ga_cloud",
                    "requiresHumanApprovalOnApiPublish": True,
                },
                "threads": {
                    "analyticsOptInDefault": True,
                    "apiVersion": "test-value",
                    "credentialsModesSupported": ["managed_oauth"],
                    "flagState": "ga_cloud",
                    "requiresHumanApprovalOnApiPublish": True,
                },
                "tiktok": {
                    "analyticsOptInDefault": True,
                    "apiVersion": "test-value",
                    "credentialsModesSupported": ["managed_oauth"],
                    "flagState": "ga_cloud",
                    "requiresHumanApprovalOnApiPublish": True,
                },
                "x": {
                    "analyticsOptInDefault": True,
                    "apiVersion": "test-value",
                    "credentialsModesSupported": ["managed_oauth"],
                    "flagState": "ga_cloud",
                    "requiresHumanApprovalOnApiPublish": True,
                },
                "youtube": {
                    "analyticsOptInDefault": True,
                    "apiVersion": "test-value",
                    "credentialsModesSupported": ["managed_oauth"],
                    "flagState": "ga_cloud",
                    "requiresHumanApprovalOnApiPublish": True,
                },
            },
        }
    }
    instance = CapabilitiesEnvelope.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
