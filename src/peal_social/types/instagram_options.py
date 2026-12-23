from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .instagram_format import InstagramFormat
from .instagram_trial_reel import InstagramTrialReel


class InstagramOptions(BaseModel):
    """Instagram feed, carousel, Reels, and Stories publishing options.

    :param audio_name: audio_name, defaults to None
    :type audio_name: str, optional
    :param collaborators: collaborators, defaults to None
    :type collaborators: List[str], optional
    :param cover_media_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens, defaults to None
    :type cover_media_id: str, optional
    :param format: Instagram post format: `feed` (image, carousel, or Reel) or `story` (photo/video)., defaults to None
    :type format: InstagramFormat, optional
    :param platform: Target platform: `instagram`.
    :type platform: Any
    :param share_to_feed: share_to_feed, defaults to None
    :type share_to_feed: bool, optional
    :param thumb_offset_ms: thumb_offset_ms, defaults to None
    :type thumb_offset_ms: int, optional
    :param trial_reel: How an Instagram trial reel graduates to followers., defaults to None
    :type trial_reel: InstagramTrialReel, optional
    """

    audio_name: Optional[str] = Field(
        validation_alias="audioName", serialization_alias="audioName", default=None
    )
    collaborators: Optional[List[str]] = Field(default=None)
    cover_media_id: Optional[str] = Field(
        validation_alias="coverMediaId",
        serialization_alias="coverMediaId",
        default=None,
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    format: Optional[InstagramFormat] = Field(
        default=None,
        description="Instagram post format: `feed` (image, carousel, or Reel) or `story` (photo/video).",
    )
    platform: Any = Field(description="Target platform: `instagram`.")
    share_to_feed: Optional[bool] = Field(
        validation_alias="shareToFeed", serialization_alias="shareToFeed", default=None
    )
    thumb_offset_ms: Optional[int] = Field(
        validation_alias="thumbOffsetMs",
        serialization_alias="thumbOffsetMs",
        default=None,
    )
    trial_reel: Optional[InstagramTrialReel] = Field(
        validation_alias="trialReel",
        serialization_alias="trialReel",
        default=None,
        description="How an Instagram trial reel graduates to followers.",
    )
