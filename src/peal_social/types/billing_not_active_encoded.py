from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

BillingNotActiveEncodedTag = typing.Union[
    typing.Literal["BillingNotActive"], typing.Any
]


class BillingNotActiveEncoded(BaseModel):
    """BillingNotActiveEncoded

    :param tag: tag
    :type tag: BillingNotActiveEncodedTag
    """

    tag: BillingNotActiveEncodedTag = Field(
        validation_alias="_tag", serialization_alias="_tag", default="BillingNotActive"
    )
