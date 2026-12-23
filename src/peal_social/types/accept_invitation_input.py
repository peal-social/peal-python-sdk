from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class AcceptInvitationInput(BaseModel):
    """AcceptInvitationInput

    :param email: email
    :type email: str
    :param invitation_id: invitation_id
    :type invitation_id: str
    :param user_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type user_id: str
    :param workspace_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type workspace_id: str
    """

    email: str
    invitation_id: str = Field(
        validation_alias="invitationId", serialization_alias="invitationId"
    )
    user_id: str = Field(
        validation_alias="userId",
        serialization_alias="userId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    workspace_id: str = Field(
        validation_alias="workspaceId",
        serialization_alias="workspaceId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
