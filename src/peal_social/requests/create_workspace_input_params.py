from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict


CreateWorkspaceInputParams = TypedDict(
    "CreateWorkspaceInputParams",
    {
        "name": "str",
        "ownerId": "str",
        "slug": "str",
        "timeZone": "str",
        "workspaceId": "str",
    },
)
