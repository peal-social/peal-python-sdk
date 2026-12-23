from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict


RenameWorkspaceInputParams = TypedDict(
    "RenameWorkspaceInputParams",
    {
        "name": "str",
        "timeZone": "str",
        "workspaceId": "str",
    },
)
