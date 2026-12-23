from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

ApprovePostResponseStatus = typing.Union[typing.Literal["approved"], typing.Any]


class ApprovePostResponse(BaseModel):
    """Interactive human approval confirmation for a YouTube or review-gated post.

    :param approved_by: approved_by
    :type approved_by: str
    :param post_id: post_id
    :type post_id: str
    :param status: status
    :type status: ApprovePostResponseStatus
    """

    approved_by: str = Field(
        validation_alias="approvedBy", serialization_alias="approvedBy"
    )
    post_id: str = Field(validation_alias="postId", serialization_alias="postId")
    status: ApprovePostResponseStatus = Field(default="approved")
