from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import AnalyticsBackfillPendingResponseBackfillPending
from ..types import AnalyticsBackfillPendingResponseStrictSeparationInvariant


AnalyticsBackfillPendingResponseParams = TypedDict(
    "AnalyticsBackfillPendingResponseParams",
    {
        "backfillJobId": "str",
        "backfillPending": "AnalyticsBackfillPendingResponseBackfillPending",
        "estimatedReadyInSeconds": "int",
        "strictSeparationInvariant": "AnalyticsBackfillPendingResponseStrictSeparationInvariant",
    },
)
