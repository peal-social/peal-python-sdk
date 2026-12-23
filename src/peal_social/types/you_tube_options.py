from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .you_tube_license import YouTubeLicense
from .you_tube_privacy import YouTubePrivacy


class YouTubeOptions(BaseModel):
    """YouTube video and Shorts publishing options.

    :param category_id: category_id, defaults to None
    :type category_id: str, optional
    :param contains_synthetic_media: contains_synthetic_media, defaults to None
    :type contains_synthetic_media: bool, optional
    :param default_language: default_language, defaults to None
    :type default_language: str, optional
    :param embeddable: embeddable, defaults to None
    :type embeddable: bool, optional
    :param license: YouTube video licence (`youtube` or `creativeCommon`)., defaults to None
    :type license: YouTubeLicense, optional
    :param made_for_kids: made_for_kids, defaults to None
    :type made_for_kids: bool, optional
    :param notify_subscribers: notify_subscribers, defaults to None
    :type notify_subscribers: bool, optional
    :param platform: Target platform: `youtube`.
    :type platform: Any
    :param privacy: YouTube video visibility (`public`, `unlisted`, or `private`)., defaults to None
    :type privacy: YouTubePrivacy, optional
    :param public_stats_viewable: public_stats_viewable, defaults to None
    :type public_stats_viewable: bool, optional
    :param recording_date: recording_date, defaults to None
    :type recording_date: str, optional
    :param tags: tags, defaults to None
    :type tags: List[str], optional
    :param thumbnail_media_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens, defaults to None
    :type thumbnail_media_id: str, optional
    :param title: title, defaults to None
    :type title: str, optional
    """

    category_id: Optional[str] = Field(
        validation_alias="categoryId", serialization_alias="categoryId", default=None
    )
    contains_synthetic_media: Optional[bool] = Field(
        validation_alias="containsSyntheticMedia",
        serialization_alias="containsSyntheticMedia",
        default=None,
    )
    default_language: Optional[str] = Field(
        validation_alias="defaultLanguage",
        serialization_alias="defaultLanguage",
        default=None,
    )
    embeddable: Optional[bool] = Field(default=None)
    license: Optional[YouTubeLicense] = Field(
        default=None,
        description="YouTube video licence (`youtube` or `creativeCommon`).",
    )
    made_for_kids: Optional[bool] = Field(
        validation_alias="madeForKids", serialization_alias="madeForKids", default=None
    )
    notify_subscribers: Optional[bool] = Field(
        validation_alias="notifySubscribers",
        serialization_alias="notifySubscribers",
        default=None,
    )
    platform: Any = Field(description="Target platform: `youtube`.")
    privacy: Optional[YouTubePrivacy] = Field(
        default=None,
        description="YouTube video visibility (`public`, `unlisted`, or `private`).",
    )
    public_stats_viewable: Optional[bool] = Field(
        validation_alias="publicStatsViewable",
        serialization_alias="publicStatsViewable",
        default=None,
    )
    recording_date: Optional[str] = Field(
        validation_alias="recordingDate",
        serialization_alias="recordingDate",
        default=None,
    )
    tags: Optional[List[str]] = Field(default=None)
    thumbnail_media_id: Optional[str] = Field(
        validation_alias="thumbnailMediaId",
        serialization_alias="thumbnailMediaId",
        default=None,
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    title: Optional[str] = Field(default=None)
