from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_error import BaseError
from .utils.base_model import BaseModel
from .api_error_code import ApiErrorCode

ApiUnauthorizedErrorEncodedTag = typing.Union[
    typing.Literal["ApiUnauthorizedError"], typing.Any
]


class ApiUnauthorizedErrorEncodedError(BaseModel):
    """ApiUnauthorizedErrorEncodedError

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


# Pydantic validation model for ApiUnauthorizedErrorEncoded
class ApiUnauthorizedErrorEncodedData(BaseModel):
    """ApiUnauthorizedErrorEncoded

    :param tag: tag
    :type tag: ApiUnauthorizedErrorEncodedTag
    :param error: error
    :type error: ApiUnauthorizedErrorEncodedError
    """

    tag: ApiUnauthorizedErrorEncodedTag = Field(
        validation_alias="_tag",
        serialization_alias="_tag",
        default="ApiUnauthorizedError",
    )
    error: ApiUnauthorizedErrorEncodedError


# Error exception class
class ApiUnauthorizedErrorEncoded(BaseError):
    """ApiUnauthorizedErrorEncoded

    :param tag: tag
    :type tag: ApiUnauthorizedErrorEncodedTag
    :param error: error
    :type error: ApiUnauthorizedErrorEncodedError
    """

    _model_class = ApiUnauthorizedErrorEncodedData
