from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

LastOwnerRequiredEncodedTag = typing.Union[
    typing.Literal["LastOwnerRequired"], typing.Any
]


class LastOwnerRequiredEncoded(BaseModel):
    """LastOwnerRequiredEncoded

    :param tag: tag
    :type tag: LastOwnerRequiredEncodedTag
    """

    tag: LastOwnerRequiredEncodedTag = Field(
        validation_alias="_tag", serialization_alias="_tag", default="LastOwnerRequired"
    )
