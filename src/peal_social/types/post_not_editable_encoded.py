from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

PostNotEditableEncodedTag = typing.Union[typing.Literal["PostNotEditable"], typing.Any]


class PostNotEditableEncoded(BaseModel):
    """PostNotEditableEncoded

    :param tag: tag
    :type tag: PostNotEditableEncodedTag
    """

    tag: PostNotEditableEncodedTag = Field(
        validation_alias="_tag", serialization_alias="_tag", default="PostNotEditable"
    )
