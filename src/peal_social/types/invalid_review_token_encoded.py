from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

InvalidReviewTokenEncodedTag = typing.Union[
    typing.Literal["InvalidReviewToken"], typing.Any
]


class InvalidReviewTokenEncoded(BaseModel):
    """InvalidReviewTokenEncoded

    :param tag: tag
    :type tag: InvalidReviewTokenEncodedTag
    """

    tag: InvalidReviewTokenEncodedTag = Field(
        validation_alias="_tag",
        serialization_alias="_tag",
        default="InvalidReviewToken",
    )
