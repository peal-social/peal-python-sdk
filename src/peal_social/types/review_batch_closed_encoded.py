from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

ReviewBatchClosedEncodedTag = typing.Union[
    typing.Literal["ReviewBatchClosed"], typing.Any
]


class ReviewBatchClosedEncoded(BaseModel):
    """ReviewBatchClosedEncoded

    :param tag: tag
    :type tag: ReviewBatchClosedEncodedTag
    """

    tag: ReviewBatchClosedEncodedTag = Field(
        validation_alias="_tag", serialization_alias="_tag", default="ReviewBatchClosed"
    )
