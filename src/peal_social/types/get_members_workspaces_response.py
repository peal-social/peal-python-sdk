from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .workspace_role import WorkspaceRole


class GetMembersWorkspacesResponseInvitationsValue(BaseModel):
    """GetMembersWorkspacesResponseInvitationsValue

    :param email: email
    :type email: str
    :param role: A workspace member's role: owner, editor, or approver.
    :type role: WorkspaceRole
    """

    email: str
    role: WorkspaceRole = Field(
        description="A workspace member's role: owner, editor, or approver."
    )


class GetMembersWorkspacesResponse(BaseModel):
    """GetMembersWorkspacesResponse

    :param erased: erased
    :type erased: bool
    :param invitations: invitations
    :type invitations: Dict[str, GetMembersWorkspacesResponseInvitationsValue]
    :param members: members
    :type members: Dict[str, WorkspaceRole]
    :param name: name
    :type name: str
    :param slug: slug
    :type slug: str
    :param time_zone: time_zone
    :type time_zone: str
    """

    erased: bool
    invitations: Dict[str, GetMembersWorkspacesResponseInvitationsValue]
    members: Dict[str, WorkspaceRole]
    name: Optional[str]
    slug: Optional[str]
    time_zone: Optional[str] = Field(
        validation_alias="timeZone", serialization_alias="timeZone"
    )
