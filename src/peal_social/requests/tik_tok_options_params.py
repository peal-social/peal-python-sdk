from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import TikTokDeliveryMode
from ..types import TikTokPrivacyLevel


TikTokOptionsParams = TypedDict(
    "TikTokOptionsParams",
    {
        "aiGenerated": "NotRequired[bool]",
        "autoAddMusic": "NotRequired[bool]",
        "brandContent": "NotRequired[bool]",
        "brandOrganic": "NotRequired[bool]",
        "commercialContent": "NotRequired[bool]",
        "creatorInfoPreflightChecked": "NotRequired[bool]",
        "deliveryMode": "NotRequired[TikTokDeliveryMode]",
        "disableComment": "NotRequired[bool]",
        "disableDuet": "NotRequired[bool]",
        "disableStitch": "NotRequired[bool]",
        "photoCoverIndex": "NotRequired[int]",
        "photoTitle": "NotRequired[str]",
        "platform": "Any",
        "privacyLevel": "NotRequired[TikTokPrivacyLevel]",
        "videoCoverTimestampMs": "NotRequired[int]",
    },
)
