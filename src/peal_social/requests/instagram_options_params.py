from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import InstagramFormat
from ..types import InstagramTrialReel


InstagramOptionsParams = TypedDict(
    "InstagramOptionsParams",
    {
        "audioName": "NotRequired[str]",
        "collaborators": "NotRequired[List[str]]",
        "coverMediaId": "NotRequired[str]",
        "format": "NotRequired[InstagramFormat]",
        "platform": "Any",
        "shareToFeed": "NotRequired[bool]",
        "thumbOffsetMs": "NotRequired[int]",
        "trialReel": "NotRequired[InstagramTrialReel]",
    },
)
