from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

ProposalNotFoundEncodedTag = typing.Union[
    typing.Literal["ProposalNotFound"], typing.Any
]


class ProposalNotFoundEncoded(BaseModel):
    """ProposalNotFoundEncoded

    :param tag: tag
    :type tag: ProposalNotFoundEncodedTag
    """

    tag: ProposalNotFoundEncodedTag = Field(
        validation_alias="_tag", serialization_alias="_tag", default="ProposalNotFound"
    )
