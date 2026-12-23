from peal_social.types.you_tube_options import YouTubeOptions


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
        "categoryId": "test-value",
        "containsSyntheticMedia": True,
        "defaultLanguage": "test-value",
        "embeddable": True,
        "license": "youtube",
        "madeForKids": True,
        "notifySubscribers": True,
        "platform": {},
        "privacy": "public",
        "publicStatsViewable": True,
        "recordingDate": "test-value",
        "tags": ["test-value"],
        "thumbnailMediaId": "test-value",
        "title": "test-value",
    }
    instance = YouTubeOptions.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
