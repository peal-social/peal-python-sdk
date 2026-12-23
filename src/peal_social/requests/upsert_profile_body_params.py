from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict


UpsertProfileBodyParams = TypedDict(
    "UpsertProfileBodyParams",
    {
        "displayName": "str",
        "metadata": "NotRequired[dict]",
        "timeZone": "NotRequired[str]",
    },
)
