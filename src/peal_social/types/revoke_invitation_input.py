from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class RevokeInvitationInput(BaseModel):
    """RevokeInvitationInput

    :param invitation_id: invitation_id
    :type invitation_id: str
    :param workspace_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type workspace_id: str
    """

    invitation_id: str = Field(
        validation_alias="invitationId", serialization_alias="invitationId"
    )
    workspace_id: str = Field(
        validation_alias="workspaceId",
        serialization_alias="workspaceId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
