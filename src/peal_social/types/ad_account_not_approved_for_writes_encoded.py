from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

AdAccountNotApprovedForWritesEncodedTag = typing.Union[
    typing.Literal["AdAccountNotApprovedForWrites"], typing.Any
]


class AdAccountNotApprovedForWritesEncoded(BaseModel):
    """AdAccountNotApprovedForWritesEncoded

    :param tag: tag
    :type tag: AdAccountNotApprovedForWritesEncodedTag
    """

    tag: AdAccountNotApprovedForWritesEncodedTag = Field(
        validation_alias="_tag",
        serialization_alias="_tag",
        default="AdAccountNotApprovedForWrites",
    )
