from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

ProposalAlreadyExistsEncodedTag = typing.Union[
    typing.Literal["ProposalAlreadyExists"], typing.Any
]


class ProposalAlreadyExistsEncoded(BaseModel):
    """ProposalAlreadyExistsEncoded

    :param tag: tag
    :type tag: ProposalAlreadyExistsEncodedTag
    """

    tag: ProposalAlreadyExistsEncodedTag = Field(
        validation_alias="_tag",
        serialization_alias="_tag",
        default="ProposalAlreadyExists",
    )
