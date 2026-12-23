from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import ReviewPostInputDecision


ReviewPostInputParams = TypedDict(
    "ReviewPostInputParams",
    {
        "comment": "str",
        "decision": "ReviewPostInputDecision",
        "postId": "str",
        "reviewerName": "str",
        "workspaceId": "str",
    },
)
