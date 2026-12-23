from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import CreateConnectSessionRequestCredentialsMode
from ..types import SocialPlatform


CreateConnectSessionRequestParams = TypedDict(
    "CreateConnectSessionRequestParams",
    {
        "credentialsMode": "NotRequired[CreateConnectSessionRequestCredentialsMode]",
        "headless": "NotRequired[bool]",
        "platform": "SocialPlatform",
        "profileId": "str",
        "redirectUrl": "str",
        "scopes": "NotRequired[List[str]]",
        "ttlSeconds": "NotRequired[int]",
    },
)
