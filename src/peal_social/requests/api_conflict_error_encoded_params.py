from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import ApiConflictErrorEncodedTag
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .api_conflict_error_encoded_error_params import (
        ApiConflictErrorEncodedErrorParams,
    )

ApiConflictErrorEncodedParams = TypedDict(
    "ApiConflictErrorEncodedParams",
    {
        "_tag": "ApiConflictErrorEncodedTag",
        "error": "ApiConflictErrorEncodedErrorParams",
    },
)
