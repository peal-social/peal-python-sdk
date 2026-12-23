from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import ApiUnauthorizedErrorEncodedTag
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .api_unauthorized_error_encoded_error_params import (
        ApiUnauthorizedErrorEncodedErrorParams,
    )

ApiUnauthorizedErrorEncodedParams = TypedDict(
    "ApiUnauthorizedErrorEncodedParams",
    {
        "_tag": "ApiUnauthorizedErrorEncodedTag",
        "error": "ApiUnauthorizedErrorEncodedErrorParams",
    },
)
