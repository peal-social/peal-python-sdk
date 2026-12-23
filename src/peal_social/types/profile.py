from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel


class Profile(BaseModel):
    """Multi-tenant customer profile grouping connected social & ad accounts.

    :param created_at: created_at
    :type created_at: str
    :param display_name: display_name
    :type display_name: str
    :param external_id: external_id
    :type external_id: str
    :param id: id
    :type id: str
    :param metadata: metadata
    :type metadata: Dict[str, str]
    :param organization_id: organization_id
    :type organization_id: str
    :param time_zone: time_zone
    :type time_zone: str
    :param updated_at: updated_at
    :type updated_at: str
    """

    created_at: str = Field(
        validation_alias="createdAt", serialization_alias="createdAt"
    )
    display_name: str = Field(
        validation_alias="displayName", serialization_alias="displayName"
    )
    external_id: str = Field(
        validation_alias="externalId", serialization_alias="externalId"
    )
    id: str
    metadata: Dict[str, str]
    organization_id: str = Field(
        validation_alias="organizationId", serialization_alias="organizationId"
    )
    time_zone: str = Field(validation_alias="timeZone", serialization_alias="timeZone")
    updated_at: str = Field(
        validation_alias="updatedAt", serialization_alias="updatedAt"
    )
