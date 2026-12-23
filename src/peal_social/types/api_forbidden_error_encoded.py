from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_error import BaseError
from .utils.base_model import BaseModel
from .api_error_code import ApiErrorCode

ApiForbiddenErrorEncodedTag = typing.Union[
    typing.Literal["ApiForbiddenError"], typing.Any
]


class ApiForbiddenErrorEncodedError(BaseModel):
    """ApiForbiddenErrorEncodedError

    :param code: Canonical machine-readable Peal API error code.
    :type code: ApiErrorCode
    :param hint: hint, defaults to None
    :type hint: str, optional
    :param message: message
    :type message: str
    :param retryable: retryable
    :type retryable: bool
    """

    code: ApiErrorCode = Field(
        description="Canonical machine-readable Peal API error code."
    )
    hint: Optional[str] = Field(default=None)
    message: str
    retryable: bool


# Pydantic validation model for ApiForbiddenErrorEncoded
class ApiForbiddenErrorEncodedData(BaseModel):
    """ApiForbiddenErrorEncoded

    :param tag: tag
    :type tag: ApiForbiddenErrorEncodedTag
    :param error: error
    :type error: ApiForbiddenErrorEncodedError
    """

    tag: ApiForbiddenErrorEncodedTag = Field(
        validation_alias="_tag", serialization_alias="_tag", default="ApiForbiddenError"
    )
    error: ApiForbiddenErrorEncodedError


# Error exception class
class ApiForbiddenErrorEncoded(BaseError):
    """ApiForbiddenErrorEncoded

    :param tag: tag
    :type tag: ApiForbiddenErrorEncodedTag
    :param error: error
    :type error: ApiForbiddenErrorEncodedError
    """

    _model_class = ApiForbiddenErrorEncodedData
