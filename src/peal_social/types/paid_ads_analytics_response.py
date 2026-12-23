from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .paid_ad_daily_metric import PaidAdDailyMetric
from .pagination_meta import PaginationMeta

PaidAdsAnalyticsResponseStrictSeparationInvariant = typing.Union[
    typing.Literal["organic_and_paid_never_blended"], typing.Any
]


class PaidAdsAnalyticsResponse(BaseModel):
    """Strictly paid ad campaign/adset/ad daily metrics (requires `ads:read` scope).

    :param data: data
    :type data: List[PaidAdDailyMetric]
    :param pagination: Opaque keyset pagination cursor metadata.
    :type pagination: PaginationMeta
    :param strict_separation_invariant: strict_separation_invariant
    :type strict_separation_invariant: PaidAdsAnalyticsResponseStrictSeparationInvariant
    """

    data: List[PaidAdDailyMetric]
    pagination: PaginationMeta = Field(
        description="Opaque keyset pagination cursor metadata."
    )
    strict_separation_invariant: PaidAdsAnalyticsResponseStrictSeparationInvariant = (
        Field(
            validation_alias="strictSeparationInvariant",
            serialization_alias="strictSeparationInvariant",
            default="organic_and_paid_never_blended",
        )
    )
