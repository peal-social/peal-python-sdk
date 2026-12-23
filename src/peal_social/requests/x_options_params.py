from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import XReplySettings


XOptionsParams = TypedDict(
    "XOptionsParams",
    {
        "communityId": "NotRequired[str]",
        "madeWithAi": "NotRequired[bool]",
        "paidPartnership": "NotRequired[bool]",
        "platform": "Any",
        "replySettings": "NotRequired[XReplySettings]",
        "shareWithFollowers": "NotRequired[bool]",
    },
)
