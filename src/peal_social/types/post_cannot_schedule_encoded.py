from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

PostCannotScheduleEncodedTag = typing.Union[
    typing.Literal["PostCannotSchedule"], typing.Any
]


class PostCannotScheduleEncoded(BaseModel):
    """PostCannotScheduleEncoded

    :param tag: tag
    :type tag: PostCannotScheduleEncodedTag
    """

    tag: PostCannotScheduleEncodedTag = Field(
        validation_alias="_tag",
        serialization_alias="_tag",
        default="PostCannotSchedule",
    )
