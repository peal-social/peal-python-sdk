from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

ConnectionDisconnectedEncodedTag = typing.Union[
    typing.Literal["ConnectionDisconnected"], typing.Any
]


class ConnectionDisconnectedEncoded(BaseModel):
    """ConnectionDisconnectedEncoded

    :param tag: tag
    :type tag: ConnectionDisconnectedEncodedTag
    """

    tag: ConnectionDisconnectedEncodedTag = Field(
        validation_alias="_tag",
        serialization_alias="_tag",
        default="ConnectionDisconnected",
    )
