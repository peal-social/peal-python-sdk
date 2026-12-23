from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

InvitationNotFoundEncodedTag = typing.Union[
    typing.Literal["InvitationNotFound"], typing.Any
]


class InvitationNotFoundEncoded(BaseModel):
    """InvitationNotFoundEncoded

    :param tag: tag
    :type tag: InvitationNotFoundEncodedTag
    """

    tag: InvitationNotFoundEncodedTag = Field(
        validation_alias="_tag",
        serialization_alias="_tag",
        default="InvitationNotFound",
    )
