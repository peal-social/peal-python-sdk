from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

AdAccountCurrencyUnknownEncodedTag = typing.Union[
    typing.Literal["AdAccountCurrencyUnknown"], typing.Any
]


class AdAccountCurrencyUnknownEncoded(BaseModel):
    """AdAccountCurrencyUnknownEncoded

    :param tag: tag
    :type tag: AdAccountCurrencyUnknownEncodedTag
    """

    tag: AdAccountCurrencyUnknownEncodedTag = Field(
        validation_alias="_tag",
        serialization_alias="_tag",
        default="AdAccountCurrencyUnknown",
    )
