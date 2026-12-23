from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict


CreatePostInputTargetsItemOverridePartsItemParams = TypedDict(
    "CreatePostInputTargetsItemOverridePartsItemParams",
    {
        "altTextByMediaId": "NotRequired[dict]",
        "mediaIds": "List[str]",
        "text": "str",
    },
)
