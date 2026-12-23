from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_error import BaseError
from .utils.base_model import BaseModel

ForbiddenEncodedTag = typing.Union[typing.Literal["Forbidden"], typing.Any]


# Pydantic validation model for ForbiddenEncoded
class ForbiddenEncodedData(BaseModel):
    """ForbiddenEncoded

    :param tag: tag
    :type tag: ForbiddenEncodedTag
    :param reason: reason
    :type reason: str
    """

    tag: ForbiddenEncodedTag = Field(
        validation_alias="_tag", serialization_alias="_tag", default="Forbidden"
    )
    reason: str


# Error exception class
class ForbiddenEncoded(BaseError):
    """ForbiddenEncoded

    :param tag: tag
    :type tag: ForbiddenEncodedTag
    :param reason: reason
    :type reason: str
    """

    _model_class = ForbiddenEncodedData
