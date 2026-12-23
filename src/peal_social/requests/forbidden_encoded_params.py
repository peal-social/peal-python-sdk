from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import ForbiddenEncodedTag


ForbiddenEncodedParams = TypedDict(
    "ForbiddenEncodedParams",
    {
        "_tag": "ForbiddenEncodedTag",
        "reason": "str",
    },
)
