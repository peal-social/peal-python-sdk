from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import SocialPlatform
from ..types import GetAnalyticsResponseOrganicPostsValueSource


GetAnalyticsResponseOrganicPostsValueParams = TypedDict(
    "GetAnalyticsResponseOrganicPostsValueParams",
    {
        "comments": "int",
        "impressions": "int",
        "likes": "int",
        "platform": "SocialPlatform",
        "postId": "str",
        "saves": "int",
        "shares": "int",
        "socialAccountId": "NotRequired[str]",
        "source": "GetAnalyticsResponseOrganicPostsValueSource",
        "syncedAt": "NotRequired[str]",
        "views": "int",
    },
)
