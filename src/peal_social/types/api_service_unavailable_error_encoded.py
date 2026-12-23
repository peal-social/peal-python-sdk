from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_error import BaseError
from .utils.base_model import BaseModel
from .api_error_code import ApiErrorCode

ApiServiceUnavailableErrorEncodedTag = typing.Union[
    typing.Literal["ApiServiceUnavailableError"], typing.Any
]


class ApiServiceUnavailableErrorEncodedError(BaseModel):
    """ApiServiceUnavailableErrorEncodedError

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


# Pydantic validation model for ApiServiceUnavailableErrorEncoded
class ApiServiceUnavailableErrorEncodedData(BaseModel):
    """ApiServiceUnavailableErrorEncoded

    :param tag: tag
    :type tag: ApiServiceUnavailableErrorEncodedTag
    :param error: error
    :type error: ApiServiceUnavailableErrorEncodedError
    """

    tag: ApiServiceUnavailableErrorEncodedTag = Field(
        validation_alias="_tag",
        serialization_alias="_tag",
        default="ApiServiceUnavailableError",
    )
    error: ApiServiceUnavailableErrorEncodedError


# Error exception class
class ApiServiceUnavailableErrorEncoded(BaseError):
    """ApiServiceUnavailableErrorEncoded

    :param tag: tag
    :type tag: ApiServiceUnavailableErrorEncodedTag
    :param error: error
    :type error: ApiServiceUnavailableErrorEncodedError
    """

    _model_class = ApiServiceUnavailableErrorEncodedData
