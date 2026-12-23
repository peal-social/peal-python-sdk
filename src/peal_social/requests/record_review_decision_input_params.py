from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import RecordReviewDecisionInputDecision


RecordReviewDecisionInputParams = TypedDict(
    "RecordReviewDecisionInputParams",
    {
        "comment": "str",
        "decision": "RecordReviewDecisionInputDecision",
        "postId": "str",
        "reviewBatchId": "str",
        "reviewerName": "str",
        "tokenDigest": "str",
    },
)
