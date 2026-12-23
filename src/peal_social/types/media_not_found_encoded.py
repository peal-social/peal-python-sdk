from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

MediaNotFoundEncodedTag = typing.Union[typing.Literal["MediaNotFound"], typing.Any]


class MediaNotFoundEncoded(BaseModel):
    """MediaNotFoundEncoded

    :param tag: tag
    :type tag: MediaNotFoundEncodedTag
    """

    tag: MediaNotFoundEncodedTag = Field(
        validation_alias="_tag", serialization_alias="_tag", default="MediaNotFound"
    )
