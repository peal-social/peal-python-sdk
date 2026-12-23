from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .validate_post_response_params import ValidatePostResponseParams

ValidatePostsResponseParams = TypedDict(
    "ValidatePostsResponseParams",
    {
        "data": "ValidatePostResponseParams",
    },
)
