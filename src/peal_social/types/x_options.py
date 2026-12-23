from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .x_reply_settings import XReplySettings


class XOptions(BaseModel):
    """X publishing options (threads, self-replies, reply controls, disclosures).

    :param community_id: community_id, defaults to None
    :type community_id: str, optional
    :param made_with_ai: made_with_ai, defaults to None
    :type made_with_ai: bool, optional
    :param paid_partnership: paid_partnership, defaults to None
    :type paid_partnership: bool, optional
    :param platform: Target platform: `x`.
    :type platform: Any
    :param reply_settings: Who may reply to an X post besides its author., defaults to None
    :type reply_settings: XReplySettings, optional
    :param share_with_followers: share_with_followers, defaults to None
    :type share_with_followers: bool, optional
    """

    community_id: Optional[str] = Field(
        validation_alias="communityId", serialization_alias="communityId", default=None
    )
    made_with_ai: Optional[bool] = Field(
        validation_alias="madeWithAi", serialization_alias="madeWithAi", default=None
    )
    paid_partnership: Optional[bool] = Field(
        validation_alias="paidPartnership",
        serialization_alias="paidPartnership",
        default=None,
    )
    platform: Any = Field(description="Target platform: `x`.")
    reply_settings: Optional[XReplySettings] = Field(
        validation_alias="replySettings",
        serialization_alias="replySettings",
        default=None,
        description="Who may reply to an X post besides its author.",
    )
    share_with_followers: Optional[bool] = Field(
        validation_alias="shareWithFollowers",
        serialization_alias="shareWithFollowers",
        default=None,
    )
