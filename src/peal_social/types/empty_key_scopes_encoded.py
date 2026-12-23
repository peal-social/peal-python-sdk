from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

EmptyKeyScopesEncodedTag = typing.Union[typing.Literal["EmptyKeyScopes"], typing.Any]


class EmptyKeyScopesEncoded(BaseModel):
    """EmptyKeyScopesEncoded

    :param tag: tag
    :type tag: EmptyKeyScopesEncodedTag
    """

    tag: EmptyKeyScopesEncodedTag = Field(
        validation_alias="_tag", serialization_alias="_tag", default="EmptyKeyScopes"
    )
