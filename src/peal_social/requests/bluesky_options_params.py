from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import BlueskyContentLabel
from ..types import BlueskyReplies


BlueskyOptionsParams = TypedDict(
    "BlueskyOptionsParams",
    {
        "contentLabel": "NotRequired[BlueskyContentLabel]",
        "disableQuotes": "NotRequired[bool]",
        "languages": "NotRequired[List[str]]",
        "platform": "Any",
        "replies": "NotRequired[BlueskyReplies]",
        "replyFollowers": "NotRequired[bool]",
        "replyFollowing": "NotRequired[bool]",
        "replyMentioned": "NotRequired[bool]",
    },
)
