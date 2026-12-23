from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import GetReviewsResponseBatchesValueStatus


GetReviewsResponseBatchesValueParams = TypedDict(
    "GetReviewsResponseBatchesValueParams",
    {
        "decidedCount": "int",
        "expiresAt": "str",
        "postCount": "int",
        "status": "GetReviewsResponseBatchesValueStatus",
        "title": "str",
    },
)
