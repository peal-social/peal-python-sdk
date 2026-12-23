from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

MemberAlreadyExistsEncodedTag = typing.Union[
    typing.Literal["MemberAlreadyExists"], typing.Any
]


class MemberAlreadyExistsEncoded(BaseModel):
    """MemberAlreadyExistsEncoded

    :param tag: tag
    :type tag: MemberAlreadyExistsEncodedTag
    """

    tag: MemberAlreadyExistsEncodedTag = Field(
        validation_alias="_tag",
        serialization_alias="_tag",
        default="MemberAlreadyExists",
    )
