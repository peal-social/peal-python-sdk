from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import ApprovePostResponseStatus


ApprovePostResponseParams = TypedDict(
    "ApprovePostResponseParams",
    {
        "approvedBy": "str",
        "postId": "str",
        "status": "ApprovePostResponseStatus",
    },
)
