from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

ApiKeyNotFoundEncodedTag = typing.Union[typing.Literal["ApiKeyNotFound"], typing.Any]


class ApiKeyNotFoundEncoded(BaseModel):
    """ApiKeyNotFoundEncoded

    :param tag: tag
    :type tag: ApiKeyNotFoundEncodedTag
    """

    tag: ApiKeyNotFoundEncodedTag = Field(
        validation_alias="_tag", serialization_alias="_tag", default="ApiKeyNotFound"
    )
