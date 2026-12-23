from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_error import BaseError
from .utils.base_model import BaseModel
from .api_error_code import ApiErrorCode

ApiConflictErrorEncodedTag = typing.Union[
    typing.Literal["ApiConflictError"], typing.Any
]


class ApiConflictErrorEncodedError(BaseModel):
    """ApiConflictErrorEncodedError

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


# Pydantic validation model for ApiConflictErrorEncoded
class ApiConflictErrorEncodedData(BaseModel):
    """ApiConflictErrorEncoded

    :param tag: tag
    :type tag: ApiConflictErrorEncodedTag
    :param error: error
    :type error: ApiConflictErrorEncodedError
    """

    tag: ApiConflictErrorEncodedTag = Field(
        validation_alias="_tag", serialization_alias="_tag", default="ApiConflictError"
    )
    error: ApiConflictErrorEncodedError


# Error exception class
class ApiConflictErrorEncoded(BaseError):
    """ApiConflictErrorEncoded

    :param tag: tag
    :type tag: ApiConflictErrorEncodedTag
    :param error: error
    :type error: ApiConflictErrorEncodedError
    """

    _model_class = ApiConflictErrorEncodedData
