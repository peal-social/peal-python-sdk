from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_error import BaseError
from .utils.base_model import BaseModel

NotSignedInEncodedTag = typing.Union[typing.Literal["NotSignedIn"], typing.Any]


# Pydantic validation model for NotSignedInEncoded
class NotSignedInEncodedData(BaseModel):
    """NotSignedInEncoded

    :param tag: tag
    :type tag: NotSignedInEncodedTag
    """

    tag: NotSignedInEncodedTag = Field(
        validation_alias="_tag", serialization_alias="_tag", default="NotSignedIn"
    )


# Error exception class
class NotSignedInEncoded(BaseError):
    """NotSignedInEncoded

    :param tag: tag
    :type tag: NotSignedInEncodedTag
    """

    _model_class = NotSignedInEncodedData
