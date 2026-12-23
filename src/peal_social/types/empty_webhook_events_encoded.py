from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

EmptyWebhookEventsEncodedTag = typing.Union[
    typing.Literal["EmptyWebhookEvents"], typing.Any
]


class EmptyWebhookEventsEncoded(BaseModel):
    """EmptyWebhookEventsEncoded

    :param tag: tag
    :type tag: EmptyWebhookEventsEncodedTag
    """

    tag: EmptyWebhookEventsEncodedTag = Field(
        validation_alias="_tag",
        serialization_alias="_tag",
        default="EmptyWebhookEvents",
    )
