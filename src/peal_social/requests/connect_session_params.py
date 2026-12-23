from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import CredentialsMode
from ..types import SocialPlatform
from ..types import ConnectSessionStatus
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .connect_session_candidates_item_params import (
        ConnectSessionCandidatesItemParams,
    )

ConnectSessionParams = TypedDict(
    "ConnectSessionParams",
    {
        "candidates": "List[ConnectSessionCandidatesItemParams]",
        "connectUrl": "str",
        "createdAt": "str",
        "credentialsMode": "CredentialsMode",
        "expiresAt": "str",
        "headless": "bool",
        "id": "str",
        "platform": "SocialPlatform",
        "profileId": "str",
        "redirectUrl": "str",
        "scopes": "List[str]",
        "selectedAccountIds": "List[str]",
        "status": "ConnectSessionStatus",
        "updatedAt": "str",
    },
)
