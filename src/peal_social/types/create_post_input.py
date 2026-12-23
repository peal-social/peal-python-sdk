from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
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


class CreatePostInputPartsItem(BaseModel):
    """CreatePostInputPartsItem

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


class CreatePostInputTargetsItemOverridePartsItem(BaseModel):
    """CreatePostInputTargetsItemOverridePartsItem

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


class CreatePostInputTargetsItem(BaseModel):
    """CreatePostInputTargetsItem

    :param first_comment: first_comment, defaults to None
    :type first_comment: str, optional
    :param options: Platform-specific publishing options for any of Peal's 8 social platforms., defaults to None
    :type options: TargetOptions, optional
    :param override_parts: override_parts, defaults to None
    :type override_parts: List[CreatePostInputTargetsItemOverridePartsItem], optional
    :param platform: One of the 8 social publishing networks natively supported by Peal.
    :type platform: SocialPlatform
    :param social_account_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type social_account_id: str
    :param target_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type target_id: str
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
    override_parts: Optional[List[CreatePostInputTargetsItemOverridePartsItem]] = Field(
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


class CreatePostInput(BaseModel):
    """CreatePostInput

    :param idempotency_key: idempotency_key
    :type idempotency_key: str
    :param parts: parts
    :type parts: List[CreatePostInputPartsItem]
    :param post_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type post_id: str
    :param targets: targets
    :type targets: List[CreatePostInputTargetsItem]
    :param title: Internal title shown in Peal and on client review links. Never published to a platform. Omit on update to keep the current title; send an empty string to clear it., defaults to None
    :type title: str, optional
    :param workspace_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type workspace_id: str
    """

    idempotency_key: str = Field(
        validation_alias="idempotencyKey", serialization_alias="idempotencyKey"
    )
    parts: List[CreatePostInputPartsItem]
    post_id: str = Field(
        validation_alias="postId",
        serialization_alias="postId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    targets: List[CreatePostInputTargetsItem]
    title: Optional[str] = Field(
        default=None,
        description="Internal title shown in Peal and on client review links. Never published to a platform. Omit on update to keep the current title; send an empty string to clear it.",
    )
    workspace_id: str = Field(
        validation_alias="workspaceId",
        serialization_alias="workspaceId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
