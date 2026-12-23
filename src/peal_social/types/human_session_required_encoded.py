from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

HumanSessionRequiredEncodedTag = typing.Union[
    typing.Literal["HumanSessionRequired"], typing.Any
]


class HumanSessionRequiredEncoded(BaseModel):
    """HumanSessionRequiredEncoded

    :param tag: tag
    :type tag: HumanSessionRequiredEncodedTag
    :param action: action
    :type action: str
    """

    tag: HumanSessionRequiredEncodedTag = Field(
        validation_alias="_tag",
        serialization_alias="_tag",
        default="HumanSessionRequired",
    )
    action: str
