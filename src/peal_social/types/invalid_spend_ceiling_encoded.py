from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

InvalidSpendCeilingEncodedTag = typing.Union[
    typing.Literal["InvalidSpendCeiling"], typing.Any
]


class InvalidSpendCeilingEncoded(BaseModel):
    """InvalidSpendCeilingEncoded

    :param tag: tag
    :type tag: InvalidSpendCeilingEncodedTag
    """

    tag: InvalidSpendCeilingEncodedTag = Field(
        validation_alias="_tag",
        serialization_alias="_tag",
        default="InvalidSpendCeiling",
    )
