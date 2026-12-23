from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

AdAccountNotFoundEncodedTag = typing.Union[
    typing.Literal["AdAccountNotFound"], typing.Any
]


class AdAccountNotFoundEncoded(BaseModel):
    """AdAccountNotFoundEncoded

    :param tag: tag
    :type tag: AdAccountNotFoundEncodedTag
    """

    tag: AdAccountNotFoundEncodedTag = Field(
        validation_alias="_tag", serialization_alias="_tag", default="AdAccountNotFound"
    )
