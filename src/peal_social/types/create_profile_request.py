from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel


class CreateProfileRequest(BaseModel):
    """Payload for creating a multi-tenant customer profile.

    :param display_name: display_name
    :type display_name: str
    :param external_id: external_id
    :type external_id: str
    :param metadata: metadata, defaults to None
    :type metadata: Dict[str, str], optional
    :param time_zone: time_zone, defaults to None
    :type time_zone: str, optional
    """

    display_name: str = Field(
        validation_alias="displayName", serialization_alias="displayName"
    )
    external_id: str = Field(
        validation_alias="externalId", serialization_alias="externalId"
    )
    metadata: Optional[Dict[str, str]] = Field(default=None)
    time_zone: Optional[str] = Field(
        validation_alias="timeZone", serialization_alias="timeZone", default=None
    )
