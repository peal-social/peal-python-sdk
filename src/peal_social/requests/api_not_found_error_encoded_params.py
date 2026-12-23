from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import ApiNotFoundErrorEncodedTag
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .api_not_found_error_encoded_error_params import (
        ApiNotFoundErrorEncodedErrorParams,
    )

ApiNotFoundErrorEncodedParams = TypedDict(
    "ApiNotFoundErrorEncodedParams",
    {
        "_tag": "ApiNotFoundErrorEncodedTag",
        "error": "ApiNotFoundErrorEncodedErrorParams",
    },
)
