from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

ReviewBatchEmptyEncodedTag = typing.Union[
    typing.Literal["ReviewBatchEmpty"], typing.Any
]


class ReviewBatchEmptyEncoded(BaseModel):
    """ReviewBatchEmptyEncoded

    :param tag: tag
    :type tag: ReviewBatchEmptyEncodedTag
    """

    tag: ReviewBatchEmptyEncodedTag = Field(
        validation_alias="_tag", serialization_alias="_tag", default="ReviewBatchEmpty"
    )
