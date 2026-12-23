from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .target_options import TargetOptions, TargetOptions_adapter
from .linked_in_options import LinkedInOptions
from .x_options import XOptions
from .instagram_options import InstagramOptions
from .facebook_options import FacebookOptions
from .tik_tok_options import TikTokOptions
from .you_tube_options import YouTubeOptions
from .threads_options import ThreadsOptions
from .bluesky_options import BlueskyOptions
from .social_platform import SocialPlatform


class GetPostsResponsePostsValuePartsItem(BaseModel):
    """GetPostsResponsePostsValuePartsItem

    :param alt_text_by_media_id: alt_text_by_media_id, defaults to None
    :type alt_text_by_media_id: Dict[str, str], optional
    :param media_ids: media_ids
    :type media_ids: List[str]
    :param text: text
    :type text: str
    """

    alt_text_by_media_id: Optional[Dict[str, str]] = Field(
        validation_alias="altTextByMediaId",
        serialization_alias="altTextByMediaId",
        default=None,
    )
    media_ids: List[str] = Field(
        validation_alias="mediaIds", serialization_alias="mediaIds"
    )
    text: str


GetPostsResponsePostsValueStatus = typing.Union[
    typing.Literal[
        "draft",
        "inReview",
        "approved",
        "scheduled",
        "publishing",
        "published",
        "partialFailure",
        "failed",
        "unconfirmed",
        "cancelled",
    ],
    typing.Any,
]


class GetPostsResponsePostsValueTargetsItemOverridePartsItem(BaseModel):
    """GetPostsResponsePostsValueTargetsItemOverridePartsItem

    :param alt_text_by_media_id: alt_text_by_media_id, defaults to None
    :type alt_text_by_media_id: Dict[str, str], optional
    :param media_ids: media_ids
    :type media_ids: List[str]
    :param text: text
    :type text: str
    """

    alt_text_by_media_id: Optional[Dict[str, str]] = Field(
        validation_alias="altTextByMediaId",
        serialization_alias="altTextByMediaId",
        default=None,
    )
    media_ids: List[str] = Field(
        validation_alias="mediaIds", serialization_alias="mediaIds"
    )
    text: str


GetPostsResponsePostsValueTargetsItemStatus = typing.Union[
    typing.Literal["pending", "published", "failed", "unconfirmed", "cancelled"],
    typing.Any,
]


class GetPostsResponsePostsValueTargetsItem(BaseModel):
    """GetPostsResponsePostsValueTargetsItem

    :param first_comment: first_comment, defaults to None
    :type first_comment: str, optional
    :param options: Platform-specific publishing options for any of Peal's 8 social platforms., defaults to None
    :type options: TargetOptions, optional
    :param override_parts: override_parts, defaults to None
    :type override_parts: List[GetPostsResponsePostsValueTargetsItemOverridePartsItem], optional
    :param platform: One of the 8 social publishing networks natively supported by Peal.
    :type platform: SocialPlatform
    :param social_account_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type social_account_id: str
    :param target_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type target_id: str
    :param status: status, defaults to None
    :type status: GetPostsResponsePostsValueTargetsItemStatus, optional
    """

    first_comment: Optional[str] = Field(
        validation_alias="firstComment",
        serialization_alias="firstComment",
        default=None,
    )
    options: Optional[TargetOptions] = Field(
        default=None,
        description="Platform-specific publishing options for any of Peal's 8 social platforms.",
    )
    override_parts: Optional[
        List[GetPostsResponsePostsValueTargetsItemOverridePartsItem]
    ] = Field(
        validation_alias="overrideParts",
        serialization_alias="overrideParts",
        default=None,
    )
    platform: SocialPlatform = Field(
        description="One of the 8 social publishing networks natively supported by Peal."
    )
    social_account_id: str = Field(
        validation_alias="socialAccountId",
        serialization_alias="socialAccountId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    target_id: str = Field(
        validation_alias="targetId",
        serialization_alias="targetId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    status: Optional[GetPostsResponsePostsValueTargetsItemStatus] = Field(default=None)


class GetPostsResponsePostsValue(BaseModel):
    """GetPostsResponsePostsValue

    :param part_count: part_count
    :type part_count: int
    :param parts: parts, defaults to None
    :type parts: List[GetPostsResponsePostsValuePartsItem], optional
    :param preview_text: preview_text
    :type preview_text: str
    :param published_at: published_at, defaults to None
    :type published_at: str, optional
    :param scheduled_at: scheduled_at
    :type scheduled_at: str
    :param status: status
    :type status: GetPostsResponsePostsValueStatus
    :param target_count: target_count
    :type target_count: int
    :param targets: targets, defaults to None
    :type targets: List[GetPostsResponsePostsValueTargetsItem], optional
    :param time_zone: time_zone, defaults to None
    :type time_zone: str, optional
    :param title: Internal title shown in Peal and on client review links. Never published to a platform. Omit on update to keep the current title; send an empty string to clear it., defaults to None
    :type title: str, optional
    """

    part_count: int = Field(
        validation_alias="partCount", serialization_alias="partCount"
    )
    parts: Optional[List[GetPostsResponsePostsValuePartsItem]] = Field(default=None)
    preview_text: str = Field(
        validation_alias="previewText", serialization_alias="previewText"
    )
    published_at: Optional[str] = Field(
        validation_alias="publishedAt", serialization_alias="publishedAt", default=None
    )
    scheduled_at: Optional[str] = Field(
        validation_alias="scheduledAt", serialization_alias="scheduledAt"
    )
    status: GetPostsResponsePostsValueStatus
    target_count: int = Field(
        validation_alias="targetCount", serialization_alias="targetCount"
    )
    targets: Optional[List[GetPostsResponsePostsValueTargetsItem]] = Field(default=None)
    time_zone: Optional[str] = Field(
        validation_alias="timeZone", serialization_alias="timeZone", default=None
    )
    title: Optional[str] = Field(
        default=None,
        description="Internal title shown in Peal and on client review links. Never published to a platform. Omit on update to keep the current title; send an empty string to clear it.",
    )


class GetPostsResponse(BaseModel):
    """GetPostsResponse

    :param posts: posts
    :type posts: Dict[str, GetPostsResponsePostsValue]
    """

    posts: Dict[str, GetPostsResponsePostsValue]
