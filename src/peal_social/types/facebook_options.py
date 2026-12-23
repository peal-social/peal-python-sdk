from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .facebook_format import FacebookFormat


class FacebookOptions(BaseModel):
    """Facebook Page feed, story, and reel publishing options.

    :param format: Facebook Page post format: `feed`, `story`, or `reel`., defaults to None
    :type format: FacebookFormat, optional
    :param platform: Target platform: `facebook`.
    :type platform: Any
    :param video_title: video_title, defaults to None
    :type video_title: str, optional
    """

    format: Optional[FacebookFormat] = Field(
        default=None,
        description="Facebook Page post format: `feed`, `story`, or `reel`.",
    )
    platform: Any = Field(description="Target platform: `facebook`.")
    video_title: Optional[str] = Field(
        validation_alias="videoTitle", serialization_alias="videoTitle", default=None
    )
