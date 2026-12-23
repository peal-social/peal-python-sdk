from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import OrganicPostsAnalyticsReadyResponseBackfillPending
from ..types import OrganicPostsAnalyticsReadyResponseStrictSeparationInvariant
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .organic_post_metric_snapshot_params import OrganicPostMetricSnapshotParams
    from .pagination_meta_params import PaginationMetaParams

OrganicPostsAnalyticsReadyResponseParams = TypedDict(
    "OrganicPostsAnalyticsReadyResponseParams",
    {
        "backfillPending": "OrganicPostsAnalyticsReadyResponseBackfillPending",
        "data": "List[OrganicPostMetricSnapshotParams]",
        "pagination": "PaginationMetaParams",
        "strictSeparationInvariant": "OrganicPostsAnalyticsReadyResponseStrictSeparationInvariant",
    },
)
