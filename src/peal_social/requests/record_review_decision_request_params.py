from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import ConsistencyMode
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .record_review_decision_input_params import RecordReviewDecisionInputParams

RecordReviewDecisionRequestParams = TypedDict(
    "RecordReviewDecisionRequestParams",
    {
        "commandId": "NotRequired[str]",
        "consistency": "NotRequired[ConsistencyMode]",
        "input": "RecordReviewDecisionInputParams",
    },
)
