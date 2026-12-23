from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import ConsistencyMode
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .revoke_review_batch_input_params import RevokeReviewBatchInputParams

RevokeReviewBatchRequestParams = TypedDict(
    "RevokeReviewBatchRequestParams",
    {
        "commandId": "NotRequired[str]",
        "consistency": "NotRequired[ConsistencyMode]",
        "input": "RevokeReviewBatchInputParams",
    },
)
