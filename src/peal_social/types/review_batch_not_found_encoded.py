from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

ReviewBatchNotFoundEncodedTag = typing.Union[
    typing.Literal["ReviewBatchNotFound"], typing.Any
]


class ReviewBatchNotFoundEncoded(BaseModel):
    """ReviewBatchNotFoundEncoded

    :param tag: tag
    :type tag: ReviewBatchNotFoundEncodedTag
    """

    tag: ReviewBatchNotFoundEncodedTag = Field(
        validation_alias="_tag",
        serialization_alias="_tag",
        default="ReviewBatchNotFound",
    )
