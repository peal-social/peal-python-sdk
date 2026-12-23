from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .social_platform import SocialPlatform

OrganicAccountMetricSnapshotScope = typing.Union[typing.Literal["organic"], typing.Any]


class OrganicAccountMetricSnapshot(BaseModel):
    """Strictly organic account-level metric snapshot; unavailable platform metrics are always `null`.

    :param connection_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type connection_id: str
    :param delta_seq: delta_seq, defaults to None
    :type delta_seq: int, optional
    :param followers_count: followers_count
    :type followers_count: int
    :param followers_delta: followers_delta
    :type followers_delta: int
    :param impressions: impressions
    :type impressions: int
    :param is_finalized: is_finalized
    :type is_finalized: bool
    :param organization_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type organization_id: str
    :param platform: One of the 8 social publishing networks natively supported by Peal.
    :type platform: SocialPlatform
    :param profile_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type profile_id: str
    :param profile_views: profile_views
    :type profile_views: int
    :param reach: reach
    :type reach: int
    :param scope: scope
    :type scope: OrganicAccountMetricSnapshotScope
    :param snapshot_date: snapshot_date
    :type snapshot_date: str
    :param synced_at: synced_at
    :type synced_at: str
    :param views: views
    :type views: int
    :param website_clicks: website_clicks
    :type website_clicks: int
    """

    connection_id: str = Field(
        validation_alias="connectionId",
        serialization_alias="connectionId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    delta_seq: Optional[int] = Field(
        validation_alias="deltaSeq", serialization_alias="deltaSeq", default=None
    )
    followers_count: Optional[int] = Field(
        validation_alias="followersCount", serialization_alias="followersCount"
    )
    followers_delta: Optional[int] = Field(
        validation_alias="followersDelta", serialization_alias="followersDelta"
    )
    impressions: Optional[int]
    is_finalized: bool = Field(
        validation_alias="isFinalized", serialization_alias="isFinalized"
    )
    organization_id: str = Field(
        validation_alias="organizationId",
        serialization_alias="organizationId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    platform: SocialPlatform = Field(
        description="One of the 8 social publishing networks natively supported by Peal."
    )
    profile_id: Optional[str] = Field(
        validation_alias="profileId", serialization_alias="profileId"
    )
    profile_views: Optional[int] = Field(
        validation_alias="profileViews", serialization_alias="profileViews"
    )
    reach: Optional[int]
    scope: OrganicAccountMetricSnapshotScope = Field(default="organic")
    snapshot_date: str = Field(
        validation_alias="snapshotDate", serialization_alias="snapshotDate"
    )
    synced_at: str = Field(validation_alias="syncedAt", serialization_alias="syncedAt")
    views: Optional[int]
    website_clicks: Optional[int] = Field(
        validation_alias="websiteClicks", serialization_alias="websiteClicks"
    )
