from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

CommandIdReusedEncodedTag = typing.Union[typing.Literal["CommandIdReused"], typing.Any]


class CommandIdReusedEncoded(BaseModel):
    """CommandIdReusedEncoded

    :param tag: tag
    :type tag: CommandIdReusedEncodedTag
    :param command_id: command_id
    :type command_id: str
    """

    tag: CommandIdReusedEncodedTag = Field(
        validation_alias="_tag", serialization_alias="_tag", default="CommandIdReused"
    )
    command_id: str = Field(
        validation_alias="commandId", serialization_alias="commandId"
    )
