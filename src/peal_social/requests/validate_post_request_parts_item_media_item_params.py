from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import MediaType


ValidatePostRequestPartsItemMediaItemParams = TypedDict(
    "ValidatePostRequestPartsItemMediaItemParams",
    {
        "altText": "NotRequired[str]",
        "byteSize": "int",
        "contentType": "MediaType",
        "durationMs": "NotRequired[int]",
        "height": "NotRequired[int]",
        "width": "NotRequired[int]",
    },
)
