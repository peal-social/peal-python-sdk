from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class RevokeConnectLinkInput(BaseModel):
    """RevokeConnectLinkInput

    :param connect_link_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type connect_link_id: str
    :param workspace_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type workspace_id: str
    """

    connect_link_id: str = Field(
        validation_alias="connectLinkId",
        serialization_alias="connectLinkId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    workspace_id: str = Field(
        validation_alias="workspaceId",
        serialization_alias="workspaceId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
