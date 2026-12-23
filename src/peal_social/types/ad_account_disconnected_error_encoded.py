from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

AdAccountDisconnectedErrorEncodedTag = typing.Union[
    typing.Literal["AdAccountDisconnectedError"], typing.Any
]


class AdAccountDisconnectedErrorEncoded(BaseModel):
    """AdAccountDisconnectedErrorEncoded

    :param tag: tag
    :type tag: AdAccountDisconnectedErrorEncodedTag
    """

    tag: AdAccountDisconnectedErrorEncodedTag = Field(
        validation_alias="_tag",
        serialization_alias="_tag",
        default="AdAccountDisconnectedError",
    )
