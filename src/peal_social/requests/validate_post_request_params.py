from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .validate_post_request_parts_item_params import (
        ValidatePostRequestPartsItemParams,
    )
    from .validate_post_request_targets_item_params import (
        ValidatePostRequestTargetsItemParams,
    )

ValidatePostRequestParams = TypedDict(
    "ValidatePostRequestParams",
    {
        "parts": "List[ValidatePostRequestPartsItemParams]",
        "targets": "List[ValidatePostRequestTargetsItemParams]",
    },
)
