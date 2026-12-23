from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import ConsistencyMode
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .submit_post_for_review_input_params import SubmitPostForReviewInputParams

SubmitPostForReviewRequestParams = TypedDict(
    "SubmitPostForReviewRequestParams",
    {
        "commandId": "NotRequired[str]",
        "consistency": "NotRequired[ConsistencyMode]",
        "input": "SubmitPostForReviewInputParams",
    },
)
