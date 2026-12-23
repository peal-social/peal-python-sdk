from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict


RemoveMemberInputParams = TypedDict(
    "RemoveMemberInputParams",
    {
        "userId": "str",
        "workspaceId": "str",
    },
)
