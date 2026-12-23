from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict


AcceptInvitationInputParams = TypedDict(
    "AcceptInvitationInputParams",
    {
        "email": "str",
        "invitationId": "str",
        "userId": "str",
        "workspaceId": "str",
    },
)
