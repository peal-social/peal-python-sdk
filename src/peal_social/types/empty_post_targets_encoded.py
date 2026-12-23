from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

EmptyPostTargetsEncodedTag = typing.Union[
    typing.Literal["EmptyPostTargets"], typing.Any
]


class EmptyPostTargetsEncoded(BaseModel):
    """EmptyPostTargetsEncoded

    :param tag: tag
    :type tag: EmptyPostTargetsEncodedTag
    """

    tag: EmptyPostTargetsEncodedTag = Field(
        validation_alias="_tag", serialization_alias="_tag", default="EmptyPostTargets"
    )
