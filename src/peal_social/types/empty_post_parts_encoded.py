from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

EmptyPostPartsEncodedTag = typing.Union[typing.Literal["EmptyPostParts"], typing.Any]


class EmptyPostPartsEncoded(BaseModel):
    """EmptyPostPartsEncoded

    :param tag: tag
    :type tag: EmptyPostPartsEncodedTag
    """

    tag: EmptyPostPartsEncodedTag = Field(
        validation_alias="_tag", serialization_alias="_tag", default="EmptyPostParts"
    )
