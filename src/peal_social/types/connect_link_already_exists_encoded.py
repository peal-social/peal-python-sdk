from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

ConnectLinkAlreadyExistsEncodedTag = typing.Union[
    typing.Literal["ConnectLinkAlreadyExists"], typing.Any
]


class ConnectLinkAlreadyExistsEncoded(BaseModel):
    """ConnectLinkAlreadyExistsEncoded

    :param tag: tag
    :type tag: ConnectLinkAlreadyExistsEncodedTag
    """

    tag: ConnectLinkAlreadyExistsEncodedTag = Field(
        validation_alias="_tag",
        serialization_alias="_tag",
        default="ConnectLinkAlreadyExists",
    )
