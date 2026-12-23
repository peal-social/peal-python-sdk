from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

MemberNotFoundEncodedTag = typing.Union[typing.Literal["MemberNotFound"], typing.Any]


class MemberNotFoundEncoded(BaseModel):
    """MemberNotFoundEncoded

    :param tag: tag
    :type tag: MemberNotFoundEncodedTag
    """

    tag: MemberNotFoundEncodedTag = Field(
        validation_alias="_tag", serialization_alias="_tag", default="MemberNotFound"
    )
