from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import AnalyticsDeltaPageStrictSeparationInvariant
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .organic_account_metric_snapshot_params import (
        OrganicAccountMetricSnapshotParams,
    )
    from .organic_post_metric_snapshot_params import OrganicPostMetricSnapshotParams
    from .paid_ad_daily_metric_params import PaidAdDailyMetricParams

AnalyticsDeltaPageParams = TypedDict(
    "AnalyticsDeltaPageParams",
    {
        "cursor": "str",
        "hasMore": "bool",
        "nextCursor": "str",
        "organicAccounts": "List[OrganicAccountMetricSnapshotParams]",
        "organicPosts": "List[OrganicPostMetricSnapshotParams]",
        "paidAds": "List[PaidAdDailyMetricParams]",
        "paidAdsIncluded": "bool",
        "strictSeparationInvariant": "AnalyticsDeltaPageStrictSeparationInvariant",
    },
)
