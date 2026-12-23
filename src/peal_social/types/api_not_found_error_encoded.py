from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_error import BaseError
from .utils.base_model import BaseModel
from .api_error_code import ApiErrorCode

ApiNotFoundErrorEncodedTag = typing.Union[
    typing.Literal["ApiNotFoundError"], typing.Any
]


class ApiNotFoundErrorEncodedError(BaseModel):
    """ApiNotFoundErrorEncodedError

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


# Pydantic validation model for ApiNotFoundErrorEncoded
class ApiNotFoundErrorEncodedData(BaseModel):
    """ApiNotFoundErrorEncoded

    :param tag: tag
    :type tag: ApiNotFoundErrorEncodedTag
    :param error: error
    :type error: ApiNotFoundErrorEncodedError
    """

    tag: ApiNotFoundErrorEncodedTag = Field(
        validation_alias="_tag", serialization_alias="_tag", default="ApiNotFoundError"
    )
    error: ApiNotFoundErrorEncodedError


# Error exception class
class ApiNotFoundErrorEncoded(BaseError):
    """ApiNotFoundErrorEncoded

    :param tag: tag
    :type tag: ApiNotFoundErrorEncodedTag
    :param error: error
    :type error: ApiNotFoundErrorEncodedError
    """

    _model_class = ApiNotFoundErrorEncodedData
