from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import MediaType


IngestMediaFromUrlRequestParams = TypedDict(
    "IngestMediaFromUrlRequestParams",
    {
        "fileName": "str",
        "mimeType": "NotRequired[MediaType]",
        "profileId": "NotRequired[str]",
        "sourceUrl": "str",
    },
)
