from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import AdNetwork
from ..types import SocialPlatform


CreateConnectLinkInputParams = TypedDict(
    "CreateConnectLinkInputParams",
    {
        "allowedAdNetworks": "List[AdNetwork]",
        "allowedPlatforms": "List[SocialPlatform]",
        "connectLinkId": "str",
        "expiresAt": "str",
        "label": "str",
        "maxUses": "int",
        "tokenDigest": "str",
        "workspaceId": "str",
    },
)
