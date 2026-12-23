from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import RetryPostTargetResponseStatus


RetryPostTargetResponseParams = TypedDict(
    "RetryPostTargetResponseParams",
    {
        "postId": "str",
        "status": "RetryPostTargetResponseStatus",
        "targetId": "str",
    },
)
