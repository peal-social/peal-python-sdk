from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import WorkspaceRole


ChangeMemberRoleInputParams = TypedDict(
    "ChangeMemberRoleInputParams",
    {
        "role": "WorkspaceRole",
        "userId": "str",
        "workspaceId": "str",
    },
)
