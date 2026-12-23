from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

WebhookAlreadyExistsEncodedTag = typing.Union[
    typing.Literal["WebhookAlreadyExists"], typing.Any
]


class WebhookAlreadyExistsEncoded(BaseModel):
    """WebhookAlreadyExistsEncoded

    :param tag: tag
    :type tag: WebhookAlreadyExistsEncodedTag
    """

    tag: WebhookAlreadyExistsEncodedTag = Field(
        validation_alias="_tag",
        serialization_alias="_tag",
        default="WebhookAlreadyExists",
    )
