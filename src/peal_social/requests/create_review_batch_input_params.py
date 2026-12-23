from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict


CreateReviewBatchInputParams = TypedDict(
    "CreateReviewBatchInputParams",
    {
        "expiresAt": "str",
        "postIds": "List[str]",
        "reviewBatchId": "str",
        "title": "str",
        "tokenDigest": "str",
        "workspaceId": "str",
    },
)
