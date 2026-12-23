from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .threads_reply_control import ThreadsReplyControl


class ThreadsOptions(BaseModel):
    """Threads publishing options.

    :param is_ghost_post: is_ghost_post, defaults to None
    :type is_ghost_post: bool, optional
    :param is_spoiler_media: is_spoiler_media, defaults to None
    :type is_spoiler_media: bool, optional
    :param link_attachment: link_attachment, defaults to None
    :type link_attachment: str, optional
    :param location_id: location_id, defaults to None
    :type location_id: str, optional
    :param platform: Target platform: `threads`.
    :type platform: Any
    :param reply_control: Who may reply to a Threads post., defaults to None
    :type reply_control: ThreadsReplyControl, optional
    :param topic_tag: topic_tag, defaults to None
    :type topic_tag: str, optional
    """

    is_ghost_post: Optional[bool] = Field(
        validation_alias="isGhostPost", serialization_alias="isGhostPost", default=None
    )
    is_spoiler_media: Optional[bool] = Field(
        validation_alias="isSpoilerMedia",
        serialization_alias="isSpoilerMedia",
        default=None,
    )
    link_attachment: Optional[str] = Field(
        validation_alias="linkAttachment",
        serialization_alias="linkAttachment",
        default=None,
    )
    location_id: Optional[str] = Field(
        validation_alias="locationId", serialization_alias="locationId", default=None
    )
    platform: Any = Field(description="Target platform: `threads`.")
    reply_control: Optional[ThreadsReplyControl] = Field(
        validation_alias="replyControl",
        serialization_alias="replyControl",
        default=None,
        description="Who may reply to a Threads post.",
    )
    topic_tag: Optional[str] = Field(
        validation_alias="topicTag", serialization_alias="topicTag", default=None
    )
