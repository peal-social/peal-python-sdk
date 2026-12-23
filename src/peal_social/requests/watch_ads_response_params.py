from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict


WatchAdsResponseParams = TypedDict(
    "WatchAdsResponseParams",
    {
        "id": "NotRequired[str]",
        "event": "str",
        "data": "str",
    },
)
