from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

WebhookNotFoundEncodedTag = typing.Union[typing.Literal["WebhookNotFound"], typing.Any]


class WebhookNotFoundEncoded(BaseModel):
    """WebhookNotFoundEncoded

    :param tag: tag
    :type tag: WebhookNotFoundEncodedTag
    """

    tag: WebhookNotFoundEncodedTag = Field(
        validation_alias="_tag", serialization_alias="_tag", default="WebhookNotFound"
    )
