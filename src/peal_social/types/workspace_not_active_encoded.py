from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

WorkspaceNotActiveEncodedTag = typing.Union[
    typing.Literal["WorkspaceNotActive"], typing.Any
]


class WorkspaceNotActiveEncoded(BaseModel):
    """WorkspaceNotActiveEncoded

    :param tag: tag
    :type tag: WorkspaceNotActiveEncodedTag
    """

    tag: WorkspaceNotActiveEncodedTag = Field(
        validation_alias="_tag",
        serialization_alias="_tag",
        default="WorkspaceNotActive",
    )
