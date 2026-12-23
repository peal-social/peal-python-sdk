from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

ActiveSubscriptionBlocksCardRemovalEncodedTag = typing.Union[
    typing.Literal["ActiveSubscriptionBlocksCardRemoval"], typing.Any
]


class ActiveSubscriptionBlocksCardRemovalEncoded(BaseModel):
    """ActiveSubscriptionBlocksCardRemovalEncoded

    :param tag: tag
    :type tag: ActiveSubscriptionBlocksCardRemovalEncodedTag
    """

    tag: ActiveSubscriptionBlocksCardRemovalEncodedTag = Field(
        validation_alias="_tag",
        serialization_alias="_tag",
        default="ActiveSubscriptionBlocksCardRemoval",
    )
