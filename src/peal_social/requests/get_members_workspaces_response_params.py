from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict


GetMembersWorkspacesResponseParams = TypedDict(
    "GetMembersWorkspacesResponseParams",
    {
        "erased": "bool",
        "invitations": "dict",
        "members": "dict",
        "name": "str",
        "slug": "str",
        "timeZone": "str",
    },
)
