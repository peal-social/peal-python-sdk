from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .media_type import MediaType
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


class ValidatePostRequestPartsItemMediaItem(BaseModel):
    """ValidatePostRequestPartsItemMediaItem

    :param alt_text: alt_text, defaults to None
    :type alt_text: str, optional
    :param byte_size: byte_size
    :type byte_size: int
    :param content_type: Supported media MIME types across Peal's 8 social platforms.
    :type content_type: MediaType
    :param duration_ms: duration_ms, defaults to None
    :type duration_ms: int, optional
    :param height: height, defaults to None
    :type height: int, optional
    :param width: width, defaults to None
    :type width: int, optional
    """

    alt_text: Optional[str] = Field(
        validation_alias="altText", serialization_alias="altText", default=None
    )
    byte_size: int = Field(validation_alias="byteSize", serialization_alias="byteSize")
    content_type: MediaType = Field(
        validation_alias="contentType",
        serialization_alias="contentType",
        description="Supported media MIME types across Peal's 8 social platforms.",
    )
    duration_ms: Optional[int] = Field(
        validation_alias="durationMs", serialization_alias="durationMs", default=None
    )
    height: Optional[int] = Field(default=None)
    width: Optional[int] = Field(default=None)


class ValidatePostRequestPartsItem(BaseModel):
    """ValidatePostRequestPartsItem

    :param media: media, defaults to None
    :type media: List[ValidatePostRequestPartsItemMediaItem], optional
    :param text: text
    :type text: str
    """

    media: Optional[List[ValidatePostRequestPartsItemMediaItem]] = Field(default=None)
    text: str


class ValidatePostRequestTargetsItem(BaseModel):
    """ValidatePostRequestTargetsItem

    :param options: Platform-specific publishing options for any of Peal's 8 social platforms., defaults to None
    :type options: TargetOptions, optional
    :param platform: One of the 8 social publishing networks natively supported by Peal.
    :type platform: SocialPlatform
    :param target_id: target_id
    :type target_id: str
    """

    options: Optional[TargetOptions] = Field(
        default=None,
        description="Platform-specific publishing options for any of Peal's 8 social platforms.",
    )
    platform: SocialPlatform = Field(
        description="One of the 8 social publishing networks natively supported by Peal."
    )
    target_id: str = Field(validation_alias="targetId", serialization_alias="targetId")


class ValidatePostRequest(BaseModel):
    """Pre-flight validation payload checked against platform text, media, disclosure, and billing rules.

    :param parts: parts
    :type parts: List[ValidatePostRequestPartsItem]
    :param targets: targets
    :type targets: List[ValidatePostRequestTargetsItem]
    """

    parts: List[ValidatePostRequestPartsItem]
    targets: List[ValidatePostRequestTargetsItem]
