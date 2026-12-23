from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

ProposalNotPendingEncodedTag = typing.Union[
    typing.Literal["ProposalNotPending"], typing.Any
]


class ProposalNotPendingEncoded(BaseModel):
    """ProposalNotPendingEncoded

    :param tag: tag
    :type tag: ProposalNotPendingEncodedTag
    """

    tag: ProposalNotPendingEncodedTag = Field(
        validation_alias="_tag",
        serialization_alias="_tag",
        default="ProposalNotPending",
    )
