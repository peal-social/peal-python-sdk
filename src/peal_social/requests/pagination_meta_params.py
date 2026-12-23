from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict


PaginationMetaParams = TypedDict(
    "PaginationMetaParams",
    {
        "hasMore": "bool",
        "nextCursor": "str",
    },
)
