from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict


CreatePostInputPartsItemParams = TypedDict(
    "CreatePostInputPartsItemParams",
    {
        "altTextByMediaId": "NotRequired[dict]",
        "mediaIds": "List[str]",
        "text": "str",
    },
)
