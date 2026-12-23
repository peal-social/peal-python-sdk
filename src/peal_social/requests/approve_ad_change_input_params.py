from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict


ApproveAdChangeInputParams = TypedDict(
    "ApproveAdChangeInputParams",
    {
        "adAccountId": "str",
        "proposalId": "str",
        "remainingDaysInMonth": "NotRequired[int]",
        "workspaceId": "str",
    },
)
