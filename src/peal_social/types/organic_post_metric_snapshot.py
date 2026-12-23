from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .analytics_granularity import AnalyticsGranularity
from .social_platform import SocialPlatform

OrganicPostMetricSnapshotScope = typing.Union[typing.Literal["organic"], typing.Any]


class OrganicPostMetricSnapshot(BaseModel):
    """Strictly organic post metric snapshot; unavailable platform metrics are always `null`, never coerced to `0`.

    :param avg_watch_time_ms: avg_watch_time_ms
    :type avg_watch_time_ms: int
    :param clicks: clicks
    :type clicks: int
    :param comments: comments
    :type comments: int
    :param completion_rate: completion_rate
    :type completion_rate: float
    :param connection_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type connection_id: str
    :param delta_seq: delta_seq, defaults to None
    :type delta_seq: int, optional
    :param granularity: Time grain for a synced analytics snapshot (`day` or `lifetime`).
    :type granularity: AnalyticsGranularity
    :param impressions: impressions
    :type impressions: int
    :param is_finalized: is_finalized
    :type is_finalized: bool
    :param likes: likes
    :type likes: int
    :param organization_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type organization_id: str
    :param platform: One of the 8 social publishing networks natively supported by Peal.
    :type platform: SocialPlatform
    :param platform_post_id: platform_post_id
    :type platform_post_id: str
    :param post_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type post_id: str
    :param profile_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type profile_id: str
    :param quotes: quotes
    :type quotes: int
    :param reach: reach
    :type reach: int
    :param saves: saves
    :type saves: int
    :param scope: scope
    :type scope: OrganicPostMetricSnapshotScope
    :param shares: shares
    :type shares: int
    :param snapshot_date: snapshot_date
    :type snapshot_date: str
    :param synced_at: synced_at
    :type synced_at: str
    :param views: views
    :type views: int
    :param watch_time_ms: watch_time_ms
    :type watch_time_ms: int
    """

    avg_watch_time_ms: Optional[int] = Field(
        validation_alias="avgWatchTimeMs", serialization_alias="avgWatchTimeMs"
    )
    clicks: Optional[int]
    comments: Optional[int]
    completion_rate: Optional[float] = Field(
        validation_alias="completionRate", serialization_alias="completionRate"
    )
    connection_id: str = Field(
        validation_alias="connectionId",
        serialization_alias="connectionId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    delta_seq: Optional[int] = Field(
        validation_alias="deltaSeq", serialization_alias="deltaSeq", default=None
    )
    granularity: AnalyticsGranularity = Field(
        description="Time grain for a synced analytics snapshot (`day` or `lifetime`)."
    )
    impressions: Optional[int]
    is_finalized: bool = Field(
        validation_alias="isFinalized", serialization_alias="isFinalized"
    )
    likes: Optional[int]
    organization_id: str = Field(
        validation_alias="organizationId",
        serialization_alias="organizationId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    platform: SocialPlatform = Field(
        description="One of the 8 social publishing networks natively supported by Peal."
    )
    platform_post_id: str = Field(
        validation_alias="platformPostId", serialization_alias="platformPostId"
    )
    post_id: Optional[str] = Field(
        validation_alias="postId", serialization_alias="postId"
    )
    profile_id: Optional[str] = Field(
        validation_alias="profileId", serialization_alias="profileId"
    )
    quotes: Optional[int]
    reach: Optional[int]
    saves: Optional[int]
    scope: OrganicPostMetricSnapshotScope = Field(default="organic")
    shares: Optional[int]
    snapshot_date: str = Field(
        validation_alias="snapshotDate", serialization_alias="snapshotDate"
    )
    synced_at: str = Field(validation_alias="syncedAt", serialization_alias="syncedAt")
    views: Optional[int]
    watch_time_ms: Optional[int] = Field(
        validation_alias="watchTimeMs", serialization_alias="watchTimeMs"
    )
