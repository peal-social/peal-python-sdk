from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .tik_tok_delivery_mode import TikTokDeliveryMode
from .tik_tok_privacy_level import TikTokPrivacyLevel


class TikTokOptions(BaseModel):
    """TikTok publishing options supporting both Direct Post and Draft/Inbox mode with required creator disclosures.

    :param ai_generated: ai_generated, defaults to None
    :type ai_generated: bool, optional
    :param auto_add_music: auto_add_music, defaults to None
    :type auto_add_music: bool, optional
    :param brand_content: brand_content, defaults to None
    :type brand_content: bool, optional
    :param brand_organic: brand_organic, defaults to None
    :type brand_organic: bool, optional
    :param commercial_content: commercial_content, defaults to None
    :type commercial_content: bool, optional
    :param creator_info_preflight_checked: creator_info_preflight_checked, defaults to None
    :type creator_info_preflight_checked: bool, optional
    :param delivery_mode: `directPost` publishes directly to TikTok; `draftInbox` sends the video to the creator's TikTok inbox so they can attach trending audio or final edits natively., defaults to None
    :type delivery_mode: TikTokDeliveryMode, optional
    :param disable_comment: disable_comment, defaults to None
    :type disable_comment: bool, optional
    :param disable_duet: disable_duet, defaults to None
    :type disable_duet: bool, optional
    :param disable_stitch: disable_stitch, defaults to None
    :type disable_stitch: bool, optional
    :param photo_cover_index: photo_cover_index, defaults to None
    :type photo_cover_index: int, optional
    :param photo_title: photo_title, defaults to None
    :type photo_title: str, optional
    :param platform: Target platform: `tiktok`.
    :type platform: Any
    :param privacy_level: TikTok visibility level chosen explicitly by the creator., defaults to None
    :type privacy_level: TikTokPrivacyLevel, optional
    :param video_cover_timestamp_ms: video_cover_timestamp_ms, defaults to None
    :type video_cover_timestamp_ms: int, optional
    """

    ai_generated: Optional[bool] = Field(
        validation_alias="aiGenerated", serialization_alias="aiGenerated", default=None
    )
    auto_add_music: Optional[bool] = Field(
        validation_alias="autoAddMusic",
        serialization_alias="autoAddMusic",
        default=None,
    )
    brand_content: Optional[bool] = Field(
        validation_alias="brandContent",
        serialization_alias="brandContent",
        default=None,
    )
    brand_organic: Optional[bool] = Field(
        validation_alias="brandOrganic",
        serialization_alias="brandOrganic",
        default=None,
    )
    commercial_content: Optional[bool] = Field(
        validation_alias="commercialContent",
        serialization_alias="commercialContent",
        default=None,
    )
    creator_info_preflight_checked: Optional[bool] = Field(
        validation_alias="creatorInfoPreflightChecked",
        serialization_alias="creatorInfoPreflightChecked",
        default=None,
    )
    delivery_mode: Optional[TikTokDeliveryMode] = Field(
        validation_alias="deliveryMode",
        serialization_alias="deliveryMode",
        default=None,
        description="`directPost` publishes directly to TikTok; `draftInbox` sends the video to the creator's TikTok inbox so they can attach trending audio or final edits natively.",
    )
    disable_comment: Optional[bool] = Field(
        validation_alias="disableComment",
        serialization_alias="disableComment",
        default=None,
    )
    disable_duet: Optional[bool] = Field(
        validation_alias="disableDuet", serialization_alias="disableDuet", default=None
    )
    disable_stitch: Optional[bool] = Field(
        validation_alias="disableStitch",
        serialization_alias="disableStitch",
        default=None,
    )
    photo_cover_index: Optional[int] = Field(
        validation_alias="photoCoverIndex",
        serialization_alias="photoCoverIndex",
        default=None,
    )
    photo_title: Optional[str] = Field(
        validation_alias="photoTitle", serialization_alias="photoTitle", default=None
    )
    platform: Any = Field(description="Target platform: `tiktok`.")
    privacy_level: Optional[TikTokPrivacyLevel] = Field(
        validation_alias="privacyLevel",
        serialization_alias="privacyLevel",
        default=None,
        description="TikTok visibility level chosen explicitly by the creator.",
    )
    video_cover_timestamp_ms: Optional[int] = Field(
        validation_alias="videoCoverTimestampMs",
        serialization_alias="videoCoverTimestampMs",
        default=None,
    )
