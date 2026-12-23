from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

ConnectionNotFoundEncodedTag = typing.Union[
    typing.Literal["ConnectionNotFound"], typing.Any
]


class ConnectionNotFoundEncoded(BaseModel):
    """ConnectionNotFoundEncoded

    :param tag: tag
    :type tag: ConnectionNotFoundEncodedTag
    """

    tag: ConnectionNotFoundEncodedTag = Field(
        validation_alias="_tag",
        serialization_alias="_tag",
        default="ConnectionNotFound",
    )
