from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class CreateWorkspaceInput(BaseModel):
    """CreateWorkspaceInput

    :param name: name
    :type name: str
    :param owner_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type owner_id: str
    :param slug: slug
    :type slug: str
    :param time_zone: time_zone
    :type time_zone: str
    :param workspace_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type workspace_id: str
    """

    name: str
    owner_id: str = Field(
        validation_alias="ownerId",
        serialization_alias="ownerId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    slug: str
    time_zone: str = Field(validation_alias="timeZone", serialization_alias="timeZone")
    workspace_id: str = Field(
        validation_alias="workspaceId",
        serialization_alias="workspaceId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
