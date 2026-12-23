from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

ConnectLinkNotFoundEncodedTag = typing.Union[
    typing.Literal["ConnectLinkNotFound"], typing.Any
]


class ConnectLinkNotFoundEncoded(BaseModel):
    """ConnectLinkNotFoundEncoded

    :param tag: tag
    :type tag: ConnectLinkNotFoundEncodedTag
    """

    tag: ConnectLinkNotFoundEncodedTag = Field(
        validation_alias="_tag",
        serialization_alias="_tag",
        default="ConnectLinkNotFound",
    )
