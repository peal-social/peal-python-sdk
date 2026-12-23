from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import LinkedInVisibility
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .linked_in_mention_params import LinkedInMentionParams

LinkedInOptionsParams = TypedDict(
    "LinkedInOptionsParams",
    {
        "disableReshare": "NotRequired[bool]",
        "documentTitle": "NotRequired[str]",
        "linkDescription": "NotRequired[str]",
        "linkTitle": "NotRequired[str]",
        "linkUrl": "NotRequired[str]",
        "mentions": "NotRequired[List[LinkedInMentionParams]]",
        "platform": "Any",
        "visibility": "NotRequired[LinkedInVisibility]",
    },
)
