from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import ApiForbiddenErrorEncodedTag
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .api_forbidden_error_encoded_error_params import (
        ApiForbiddenErrorEncodedErrorParams,
    )

ApiForbiddenErrorEncodedParams = TypedDict(
    "ApiForbiddenErrorEncodedParams",
    {
        "_tag": "ApiForbiddenErrorEncodedTag",
        "error": "ApiForbiddenErrorEncodedErrorParams",
    },
)
