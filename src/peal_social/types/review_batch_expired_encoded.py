from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

ReviewBatchExpiredEncodedTag = typing.Union[
    typing.Literal["ReviewBatchExpired"], typing.Any
]


class ReviewBatchExpiredEncoded(BaseModel):
    """ReviewBatchExpiredEncoded

    :param tag: tag
    :type tag: ReviewBatchExpiredEncodedTag
    """

    tag: ReviewBatchExpiredEncodedTag = Field(
        validation_alias="_tag",
        serialization_alias="_tag",
        default="ReviewBatchExpired",
    )
