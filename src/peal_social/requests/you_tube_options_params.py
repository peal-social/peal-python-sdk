from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import YouTubeLicense
from ..types import YouTubePrivacy


YouTubeOptionsParams = TypedDict(
    "YouTubeOptionsParams",
    {
        "categoryId": "NotRequired[str]",
        "containsSyntheticMedia": "NotRequired[bool]",
        "defaultLanguage": "NotRequired[str]",
        "embeddable": "NotRequired[bool]",
        "license": "NotRequired[YouTubeLicense]",
        "madeForKids": "NotRequired[bool]",
        "notifySubscribers": "NotRequired[bool]",
        "platform": "Any",
        "privacy": "NotRequired[YouTubePrivacy]",
        "publicStatsViewable": "NotRequired[bool]",
        "recordingDate": "NotRequired[str]",
        "tags": "NotRequired[List[str]]",
        "thumbnailMediaId": "NotRequired[str]",
        "title": "NotRequired[str]",
    },
)
