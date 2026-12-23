from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import OrganicAccountsAnalyticsResponseStrictSeparationInvariant
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .organic_account_metric_snapshot_params import (
        OrganicAccountMetricSnapshotParams,
    )
    from .pagination_meta_params import PaginationMetaParams

OrganicAccountsAnalyticsResponseParams = TypedDict(
    "OrganicAccountsAnalyticsResponseParams",
    {
        "data": "List[OrganicAccountMetricSnapshotParams]",
        "pagination": "PaginationMetaParams",
        "strictSeparationInvariant": "OrganicAccountsAnalyticsResponseStrictSeparationInvariant",
    },
)
