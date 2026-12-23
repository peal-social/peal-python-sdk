from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_error import BaseError
from .utils.base_model import BaseModel
from .api_error_code import ApiErrorCode

ApiBadRequestErrorEncodedTag = typing.Union[
    typing.Literal["ApiBadRequestError"], typing.Any
]


class ApiBadRequestErrorEncodedError(BaseModel):
    """ApiBadRequestErrorEncodedError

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


# Pydantic validation model for ApiBadRequestErrorEncoded
class ApiBadRequestErrorEncodedData(BaseModel):
    """ApiBadRequestErrorEncoded

    :param tag: tag
    :type tag: ApiBadRequestErrorEncodedTag
    :param error: error
    :type error: ApiBadRequestErrorEncodedError
    """

    tag: ApiBadRequestErrorEncodedTag = Field(
        validation_alias="_tag",
        serialization_alias="_tag",
        default="ApiBadRequestError",
    )
    error: ApiBadRequestErrorEncodedError


# Error exception class
class ApiBadRequestErrorEncoded(BaseError):
    """ApiBadRequestErrorEncoded

    :param tag: tag
    :type tag: ApiBadRequestErrorEncodedTag
    :param error: error
    :type error: ApiBadRequestErrorEncodedError
    """

    _model_class = ApiBadRequestErrorEncodedData
