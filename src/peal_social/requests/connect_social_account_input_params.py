from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import SocialLoginKind
from ..types import SocialPlatform


ConnectSocialAccountInputParams = TypedDict(
    "ConnectSocialAccountInputParams",
    {
        "displayName": "str",
        "externalAccountId": "str",
        "handle": "str",
        "loginKind": "SocialLoginKind",
        "platform": "SocialPlatform",
        "profileId": "NotRequired[str]",
        "socialAccountId": "str",
        "tokenExpiresAt": "str",
        "vaultRef": "str",
        "workspaceId": "str",
    },
)
