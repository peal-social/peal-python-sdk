from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import CommandIdReusedEncodedTag


CommandIdReusedEncodedParams = TypedDict(
    "CommandIdReusedEncodedParams",
    {
        "_tag": "CommandIdReusedEncodedTag",
        "commandId": "str",
    },
)
