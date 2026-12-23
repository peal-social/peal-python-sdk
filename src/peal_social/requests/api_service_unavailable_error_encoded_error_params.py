from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import ApiErrorCode


ApiServiceUnavailableErrorEncodedErrorParams = TypedDict(
    "ApiServiceUnavailableErrorEncodedErrorParams",
    {
        "code": "ApiErrorCode",
        "hint": "NotRequired[str]",
        "message": "str",
        "retryable": "bool",
    },
)
