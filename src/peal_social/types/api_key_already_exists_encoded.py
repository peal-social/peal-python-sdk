from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

ApiKeyAlreadyExistsEncodedTag = typing.Union[
    typing.Literal["ApiKeyAlreadyExists"], typing.Any
]


class ApiKeyAlreadyExistsEncoded(BaseModel):
    """ApiKeyAlreadyExistsEncoded

    :param tag: tag
    :type tag: ApiKeyAlreadyExistsEncodedTag
    """

    tag: ApiKeyAlreadyExistsEncodedTag = Field(
        validation_alias="_tag",
        serialization_alias="_tag",
        default="ApiKeyAlreadyExists",
    )
