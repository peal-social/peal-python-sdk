from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .bluesky_content_label import BlueskyContentLabel
from .bluesky_replies import BlueskyReplies


class BlueskyOptions(BaseModel):
    """Bluesky publishing options (threads, images, preserved link cards, reply gates).

    :param content_label: Self-applied content label for Bluesky media., defaults to None
    :type content_label: BlueskyContentLabel, optional
    :param disable_quotes: disable_quotes, defaults to None
    :type disable_quotes: bool, optional
    :param languages: languages, defaults to None
    :type languages: List[str], optional
    :param platform: Target platform: `bluesky`.
    :type platform: Any
    :param replies: Who may reply to a Bluesky thread., defaults to None
    :type replies: BlueskyReplies, optional
    :param reply_followers: reply_followers, defaults to None
    :type reply_followers: bool, optional
    :param reply_following: reply_following, defaults to None
    :type reply_following: bool, optional
    :param reply_mentioned: reply_mentioned, defaults to None
    :type reply_mentioned: bool, optional
    """

    content_label: Optional[BlueskyContentLabel] = Field(
        validation_alias="contentLabel",
        serialization_alias="contentLabel",
        default=None,
        description="Self-applied content label for Bluesky media.",
    )
    disable_quotes: Optional[bool] = Field(
        validation_alias="disableQuotes",
        serialization_alias="disableQuotes",
        default=None,
    )
    languages: Optional[List[str]] = Field(default=None)
    platform: Any = Field(description="Target platform: `bluesky`.")
    replies: Optional[BlueskyReplies] = Field(
        default=None, description="Who may reply to a Bluesky thread."
    )
    reply_followers: Optional[bool] = Field(
        validation_alias="replyFollowers",
        serialization_alias="replyFollowers",
        default=None,
    )
    reply_following: Optional[bool] = Field(
        validation_alias="replyFollowing",
        serialization_alias="replyFollowing",
        default=None,
    )
    reply_mentioned: Optional[bool] = Field(
        validation_alias="replyMentioned",
        serialization_alias="replyMentioned",
        default=None,
    )
