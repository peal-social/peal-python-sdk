from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict


BlueskyAppPasswordConnectRequestParams = TypedDict(
    "BlueskyAppPasswordConnectRequestParams",
    {
        "appPassword": "str",
        "identifier": "str",
        "profileId": "NotRequired[str]",
        "serviceUrl": "NotRequired[str]",
    },
)
