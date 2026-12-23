from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict


RejectAdChangeInputParams = TypedDict(
    "RejectAdChangeInputParams",
    {
        "proposalId": "str",
        "reason": "str",
        "workspaceId": "str",
    },
)
