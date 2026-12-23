from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict


UsageSummaryParams = TypedDict(
    "UsageSummaryParams",
    {
        "accountsConnected": "int",
        "dlqCount": "int",
        "planTier": "str",
        "postsPublishedThisMonth": "int",
        "profilesCount": "int",
        "webhookEndpointsActive": "int",
        "workspaceId": "str",
    },
)
