from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import AnalyticsGranularity
from ..types import SocialPlatform
from ..types import OrganicPostMetricSnapshotScope


OrganicPostMetricSnapshotParams = TypedDict(
    "OrganicPostMetricSnapshotParams",
    {
        "avgWatchTimeMs": "int",
        "clicks": "int",
        "comments": "int",
        "completionRate": "float",
        "connectionId": "str",
        "deltaSeq": "NotRequired[int]",
        "granularity": "AnalyticsGranularity",
        "impressions": "int",
        "isFinalized": "bool",
        "likes": "int",
        "organizationId": "str",
        "platform": "SocialPlatform",
        "platformPostId": "str",
        "postId": "str",
        "profileId": "str",
        "quotes": "int",
        "reach": "int",
        "saves": "int",
        "scope": "OrganicPostMetricSnapshotScope",
        "shares": "int",
        "snapshotDate": "str",
        "syncedAt": "str",
        "views": "int",
        "watchTimeMs": "int",
    },
)
