from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import WorkspaceRole


InviteMemberInputParams = TypedDict(
    "InviteMemberInputParams",
    {
        "email": "str",
        "invitationId": "str",
        "role": "WorkspaceRole",
        "workspaceId": "str",
    },
)
