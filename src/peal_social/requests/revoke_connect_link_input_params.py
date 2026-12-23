from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict


RevokeConnectLinkInputParams = TypedDict(
    "RevokeConnectLinkInputParams",
    {
        "connectLinkId": "str",
        "workspaceId": "str",
    },
)
