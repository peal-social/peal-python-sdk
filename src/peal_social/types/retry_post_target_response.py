from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

RetryPostTargetResponseStatus = typing.Union[typing.Literal["queued"], typing.Any]


class RetryPostTargetResponse(BaseModel):
    """Queued retry confirmation for a single failed delivery target.

    :param post_id: post_id
    :type post_id: str
    :param status: status
    :type status: RetryPostTargetResponseStatus
    :param target_id: target_id
    :type target_id: str
    """

    post_id: str = Field(validation_alias="postId", serialization_alias="postId")
    status: RetryPostTargetResponseStatus = Field(default="queued")
    target_id: str = Field(validation_alias="targetId", serialization_alias="targetId")
