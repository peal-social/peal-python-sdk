from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import ApiServiceUnavailableErrorEncodedTag
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .api_service_unavailable_error_encoded_error_params import (
        ApiServiceUnavailableErrorEncodedErrorParams,
    )

ApiServiceUnavailableErrorEncodedParams = TypedDict(
    "ApiServiceUnavailableErrorEncodedParams",
    {
        "_tag": "ApiServiceUnavailableErrorEncodedTag",
        "error": "ApiServiceUnavailableErrorEncodedErrorParams",
    },
)
