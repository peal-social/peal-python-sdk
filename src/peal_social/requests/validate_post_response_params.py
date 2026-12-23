from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .validate_post_response_issues_item_params import (
        ValidatePostResponseIssuesItemParams,
    )
    from .validate_post_response_warnings_item_params import (
        ValidatePostResponseWarningsItemParams,
    )

ValidatePostResponseParams = TypedDict(
    "ValidatePostResponseParams",
    {
        "issues": "List[ValidatePostResponseIssuesItemParams]",
        "valid": "bool",
        "warnings": "List[ValidatePostResponseWarningsItemParams]",
    },
)
