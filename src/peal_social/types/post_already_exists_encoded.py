from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

PostAlreadyExistsEncodedTag = typing.Union[
    typing.Literal["PostAlreadyExists"], typing.Any
]


class PostAlreadyExistsEncoded(BaseModel):
    """PostAlreadyExistsEncoded

    :param tag: tag
    :type tag: PostAlreadyExistsEncodedTag
    """

    tag: PostAlreadyExistsEncodedTag = Field(
        validation_alias="_tag", serialization_alias="_tag", default="PostAlreadyExists"
    )
