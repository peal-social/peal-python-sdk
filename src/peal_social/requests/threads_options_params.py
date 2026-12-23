from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import ThreadsReplyControl


ThreadsOptionsParams = TypedDict(
    "ThreadsOptionsParams",
    {
        "isGhostPost": "NotRequired[bool]",
        "isSpoilerMedia": "NotRequired[bool]",
        "linkAttachment": "NotRequired[str]",
        "locationId": "NotRequired[str]",
        "platform": "Any",
        "replyControl": "NotRequired[ThreadsReplyControl]",
        "topicTag": "NotRequired[str]",
    },
)
