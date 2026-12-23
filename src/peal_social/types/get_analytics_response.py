from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .ad_performance_row import AdPerformanceRow
from .social_platform import SocialPlatform

GetAnalyticsResponseOrganicPostsValueSource = typing.Union[
    typing.Literal["peal", "native"], typing.Any
]


class GetAnalyticsResponseOrganicPostsValue(BaseModel):
    """GetAnalyticsResponseOrganicPostsValue

    :param comments: comments
    :type comments: int
    :param impressions: impressions
    :type impressions: int
    :param likes: likes
    :type likes: int
    :param platform: One of the 8 social publishing networks natively supported by Peal.
    :type platform: SocialPlatform
    :param post_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type post_id: str
    :param saves: saves
    :type saves: int
    :param shares: shares
    :type shares: int
    :param social_account_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens, defaults to None
    :type social_account_id: str, optional
    :param source: source
    :type source: GetAnalyticsResponseOrganicPostsValueSource
    :param synced_at: synced_at, defaults to None
    :type synced_at: str, optional
    :param views: views
    :type views: int
    """

    comments: int
    impressions: int
    likes: int
    platform: SocialPlatform = Field(
        description="One of the 8 social publishing networks natively supported by Peal."
    )
    post_id: Optional[str] = Field(
        validation_alias="postId", serialization_alias="postId"
    )
    saves: int
    shares: int
    social_account_id: Optional[str] = Field(
        validation_alias="socialAccountId",
        serialization_alias="socialAccountId",
        default=None,
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    source: GetAnalyticsResponseOrganicPostsValueSource
    synced_at: Optional[str] = Field(
        validation_alias="syncedAt", serialization_alias="syncedAt", default=None
    )
    views: int


class GetAnalyticsResponse(BaseModel):
    """GetAnalyticsResponse

    :param organic_posts: organic_posts
    :type organic_posts: Dict[str, GetAnalyticsResponseOrganicPostsValue]
    :param paid_campaigns: paid_campaigns
    :type paid_campaigns: Dict[str, AdPerformanceRow]
    """

    organic_posts: Dict[str, GetAnalyticsResponseOrganicPostsValue] = Field(
        validation_alias="organicPosts", serialization_alias="organicPosts"
    )
    paid_campaigns: Dict[str, AdPerformanceRow] = Field(
        validation_alias="paidCampaigns", serialization_alias="paidCampaigns"
    )
