from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

ReviewBatchAlreadyExistsEncodedTag = typing.Union[
    typing.Literal["ReviewBatchAlreadyExists"], typing.Any
]


class ReviewBatchAlreadyExistsEncoded(BaseModel):
    """ReviewBatchAlreadyExistsEncoded

    :param tag: tag
    :type tag: ReviewBatchAlreadyExistsEncodedTag
    """

    tag: ReviewBatchAlreadyExistsEncodedTag = Field(
        validation_alias="_tag",
        serialization_alias="_tag",
        default="ReviewBatchAlreadyExists",
    )
