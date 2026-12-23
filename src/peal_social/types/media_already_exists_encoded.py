from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

MediaAlreadyExistsEncodedTag = typing.Union[
    typing.Literal["MediaAlreadyExists"], typing.Any
]


class MediaAlreadyExistsEncoded(BaseModel):
    """MediaAlreadyExistsEncoded

    :param tag: tag
    :type tag: MediaAlreadyExistsEncodedTag
    """

    tag: MediaAlreadyExistsEncodedTag = Field(
        validation_alias="_tag",
        serialization_alias="_tag",
        default="MediaAlreadyExists",
    )
