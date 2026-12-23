from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import BlueskyConnectionCredentialsMode
from ..types import BlueskyConnectionPlatform
from ..types import BlueskyConnectionStatus


BlueskyConnectionParams = TypedDict(
    "BlueskyConnectionParams",
    {
        "credentialsMode": "BlueskyConnectionCredentialsMode",
        "externalAccountId": "str",
        "handle": "str",
        "id": "str",
        "platform": "BlueskyConnectionPlatform",
        "profileId": "str",
        "serviceUrl": "str",
        "status": "BlueskyConnectionStatus",
    },
)
