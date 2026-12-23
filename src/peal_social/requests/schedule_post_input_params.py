from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict


SchedulePostInputParams = TypedDict(
    "SchedulePostInputParams",
    {
        "postId": "str",
        "scheduledAt": "str",
        "timeZone": "str",
        "workspaceId": "str",
    },
)
