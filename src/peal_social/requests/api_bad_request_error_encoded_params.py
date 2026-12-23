from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import ApiBadRequestErrorEncodedTag
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .api_bad_request_error_encoded_error_params import (
        ApiBadRequestErrorEncodedErrorParams,
    )

ApiBadRequestErrorEncodedParams = TypedDict(
    "ApiBadRequestErrorEncodedParams",
    {
        "_tag": "ApiBadRequestErrorEncodedTag",
        "error": "ApiBadRequestErrorEncodedErrorParams",
    },
)
