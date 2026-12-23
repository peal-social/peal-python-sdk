from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_error import BaseError
from .utils.base_model import BaseModel

ConsistencyTimeoutEncodedTag = typing.Union[
    typing.Literal["ConsistencyTimeout"], typing.Any
]


# Pydantic validation model for ConsistencyTimeoutEncoded
class ConsistencyTimeoutEncodedData(BaseModel):
    """ConsistencyTimeoutEncoded

    :param tag: tag
    :type tag: ConsistencyTimeoutEncodedTag
    :param view: view
    :type view: str
    :param key: key
    :type key: str
    :param stream: stream
    :type stream: str
    :param version: version
    :type version: float
    """

    tag: ConsistencyTimeoutEncodedTag = Field(
        validation_alias="_tag",
        serialization_alias="_tag",
        default="ConsistencyTimeout",
    )
    view: str
    key: str
    stream: str
    version: float


# Error exception class
class ConsistencyTimeoutEncoded(BaseError):
    """ConsistencyTimeoutEncoded

    :param tag: tag
    :type tag: ConsistencyTimeoutEncodedTag
    :param view: view
    :type view: str
    :param key: key
    :type key: str
    :param stream: stream
    :type stream: str
    :param version: version
    :type version: float
    """

    _model_class = ConsistencyTimeoutEncodedData
