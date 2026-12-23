from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .workspace_role import WorkspaceRole


class InviteMemberInput(BaseModel):
    """InviteMemberInput

    :param email: email
    :type email: str
    :param invitation_id: invitation_id
    :type invitation_id: str
    :param role: A workspace member's role: owner, editor, or approver.
    :type role: WorkspaceRole
    :param workspace_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type workspace_id: str
    """

    email: str
    invitation_id: str = Field(
        validation_alias="invitationId", serialization_alias="invitationId"
    )
    role: WorkspaceRole = Field(
        description="A workspace member's role: owner, editor, or approver."
    )
    workspace_id: str = Field(
        validation_alias="workspaceId",
        serialization_alias="workspaceId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
