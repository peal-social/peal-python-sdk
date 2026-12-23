from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict


GetKeysWorkspacesResponseParams = TypedDict(
    "GetKeysWorkspacesResponseParams",
    {
        "apiKeys": "dict",
        "oauthClients": "dict",
    },
)
