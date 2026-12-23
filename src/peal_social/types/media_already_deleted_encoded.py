from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

MediaAlreadyDeletedEncodedTag = typing.Union[
    typing.Literal["MediaAlreadyDeleted"], typing.Any
]


class MediaAlreadyDeletedEncoded(BaseModel):
    """MediaAlreadyDeletedEncoded

    :param tag: tag
    :type tag: MediaAlreadyDeletedEncodedTag
    """

    tag: MediaAlreadyDeletedEncodedTag = Field(
        validation_alias="_tag",
        serialization_alias="_tag",
        default="MediaAlreadyDeleted",
    )
