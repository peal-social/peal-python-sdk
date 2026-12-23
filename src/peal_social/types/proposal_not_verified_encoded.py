from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

ProposalNotVerifiedEncodedTag = typing.Union[
    typing.Literal["ProposalNotVerified"], typing.Any
]


class ProposalNotVerifiedEncoded(BaseModel):
    """ProposalNotVerifiedEncoded

    :param tag: tag
    :type tag: ProposalNotVerifiedEncodedTag
    """

    tag: ProposalNotVerifiedEncodedTag = Field(
        validation_alias="_tag",
        serialization_alias="_tag",
        default="ProposalNotVerified",
    )
