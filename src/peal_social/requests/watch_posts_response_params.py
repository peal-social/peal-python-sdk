from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict


WatchPostsResponseParams = TypedDict(
    "WatchPostsResponseParams",
    {
        "id": "NotRequired[str]",
        "event": "str",
        "data": "str",
    },
)
