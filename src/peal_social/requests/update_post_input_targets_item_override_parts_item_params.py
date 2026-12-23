from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict


UpdatePostInputTargetsItemOverridePartsItemParams = TypedDict(
    "UpdatePostInputTargetsItemOverridePartsItemParams",
    {
        "altTextByMediaId": "NotRequired[dict]",
        "mediaIds": "List[str]",
        "text": "str",
    },
)
