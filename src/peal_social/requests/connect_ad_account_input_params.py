from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import AttributionWindow
from ..types import AdNetwork


ConnectAdAccountInputParams = TypedDict(
    "ConnectAdAccountInputParams",
    {
        "adAccountId": "str",
        "currency": "NotRequired[str]",
        "defaultAttributionWindow": "AttributionWindow",
        "displayName": "str",
        "externalAccountId": "str",
        "network": "AdNetwork",
        "vaultRef": "str",
        "workspaceId": "str",
    },
)
