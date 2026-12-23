from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .organic_account_metric_snapshot import OrganicAccountMetricSnapshot
from .organic_post_metric_snapshot import OrganicPostMetricSnapshot
from .paid_ad_daily_metric import PaidAdDailyMetric

AnalyticsDeltaPageStrictSeparationInvariant = typing.Union[
    typing.Literal["organic_and_paid_never_blended"], typing.Any
]


class AnalyticsDeltaPage(BaseModel):
    """Cursor-based incremental analytics delta page strictly separating organic snapshots and paid ad metrics.

    :param cursor: cursor
    :type cursor: str
    :param has_more: has_more
    :type has_more: bool
    :param next_cursor: next_cursor
    :type next_cursor: str
    :param organic_accounts: organic_accounts
    :type organic_accounts: List[OrganicAccountMetricSnapshot]
    :param organic_posts: organic_posts
    :type organic_posts: List[OrganicPostMetricSnapshot]
    :param paid_ads: paid_ads
    :type paid_ads: List[PaidAdDailyMetric]
    :param paid_ads_included: paid_ads_included
    :type paid_ads_included: bool
    :param strict_separation_invariant: strict_separation_invariant
    :type strict_separation_invariant: AnalyticsDeltaPageStrictSeparationInvariant
    """

    cursor: str
    has_more: bool = Field(validation_alias="hasMore", serialization_alias="hasMore")
    next_cursor: str = Field(
        validation_alias="nextCursor", serialization_alias="nextCursor"
    )
    organic_accounts: List[OrganicAccountMetricSnapshot] = Field(
        validation_alias="organicAccounts", serialization_alias="organicAccounts"
    )
    organic_posts: List[OrganicPostMetricSnapshot] = Field(
        validation_alias="organicPosts", serialization_alias="organicPosts"
    )
    paid_ads: List[PaidAdDailyMetric] = Field(
        validation_alias="paidAds", serialization_alias="paidAds"
    )
    paid_ads_included: bool = Field(
        validation_alias="paidAdsIncluded", serialization_alias="paidAdsIncluded"
    )
    strict_separation_invariant: AnalyticsDeltaPageStrictSeparationInvariant = Field(
        validation_alias="strictSeparationInvariant",
        serialization_alias="strictSeparationInvariant",
        default="organic_and_paid_never_blended",
    )
