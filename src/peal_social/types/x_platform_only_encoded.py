from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

XPlatformOnlyEncodedTag = typing.Union[typing.Literal["XPlatformOnly"], typing.Any]


class XPlatformOnlyEncoded(BaseModel):
    """XPlatformOnlyEncoded

    :param tag: tag
    :type tag: XPlatformOnlyEncodedTag
    """

    tag: XPlatformOnlyEncodedTag = Field(
        validation_alias="_tag", serialization_alias="_tag", default="XPlatformOnly"
    )
