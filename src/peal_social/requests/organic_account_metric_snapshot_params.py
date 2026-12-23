from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import SocialPlatform
from ..types import OrganicAccountMetricSnapshotScope


OrganicAccountMetricSnapshotParams = TypedDict(
    "OrganicAccountMetricSnapshotParams",
    {
        "connectionId": "str",
        "deltaSeq": "NotRequired[int]",
        "followersCount": "int",
        "followersDelta": "int",
        "impressions": "int",
        "isFinalized": "bool",
        "organizationId": "str",
        "platform": "SocialPlatform",
        "profileId": "str",
        "profileViews": "int",
        "reach": "int",
        "scope": "OrganicAccountMetricSnapshotScope",
        "snapshotDate": "str",
        "syncedAt": "str",
        "views": "int",
        "websiteClicks": "int",
    },
)
