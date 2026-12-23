from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import SocialPlatform


ValidatePostResponseIssuesItemParams = TypedDict(
    "ValidatePostResponseIssuesItemParams",
    {
        "code": "str",
        "message": "str",
        "partIndex": "int",
        "platform": "SocialPlatform",
        "targetId": "str",
    },
)
