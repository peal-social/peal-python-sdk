from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import ApiScope


GetKeysWorkspacesResponseOauthClientsValueParams = TypedDict(
    "GetKeysWorkspacesResponseOauthClientsValueParams",
    {
        "clientId": "str",
        "clientName": "str",
        "scopes": "List[ApiScope]",
    },
)
