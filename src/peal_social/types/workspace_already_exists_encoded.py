from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

WorkspaceAlreadyExistsEncodedTag = typing.Union[
    typing.Literal["WorkspaceAlreadyExists"], typing.Any
]


class WorkspaceAlreadyExistsEncoded(BaseModel):
    """WorkspaceAlreadyExistsEncoded

    :param tag: tag
    :type tag: WorkspaceAlreadyExistsEncodedTag
    """

    tag: WorkspaceAlreadyExistsEncodedTag = Field(
        validation_alias="_tag",
        serialization_alias="_tag",
        default="WorkspaceAlreadyExists",
    )
