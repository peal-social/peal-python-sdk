from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import SocialLoginKind
from ..types import SocialPlatform
from ..types import GetConnectionsResponseConnectionsValueStatus


GetConnectionsResponseConnectionsValueParams = TypedDict(
    "GetConnectionsResponseConnectionsValueParams",
    {
        "displayName": "str",
        "handle": "str",
        "loginKind": "NotRequired[SocialLoginKind]",
        "platform": "SocialPlatform",
        "profileId": "NotRequired[str]",
        "status": "GetConnectionsResponseConnectionsValueStatus",
        "tokenExpiresAt": "str",
        "xAnalyticsOptIn": "bool",
    },
)
