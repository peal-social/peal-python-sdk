from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import PaidAdsAnalyticsResponseStrictSeparationInvariant
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .paid_ad_daily_metric_params import PaidAdDailyMetricParams
    from .pagination_meta_params import PaginationMetaParams

PaidAdsAnalyticsResponseParams = TypedDict(
    "PaidAdsAnalyticsResponseParams",
    {
        "data": "List[PaidAdDailyMetricParams]",
        "pagination": "PaginationMetaParams",
        "strictSeparationInvariant": "PaidAdsAnalyticsResponseStrictSeparationInvariant",
    },
)
