from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

PostNotFoundEncodedTag = typing.Union[typing.Literal["PostNotFound"], typing.Any]


class PostNotFoundEncoded(BaseModel):
    """PostNotFoundEncoded

    :param tag: tag
    :type tag: PostNotFoundEncodedTag
    """

    tag: PostNotFoundEncodedTag = Field(
        validation_alias="_tag", serialization_alias="_tag", default="PostNotFound"
    )
