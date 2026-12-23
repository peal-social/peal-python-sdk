from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import AdNetwork
from ..types import AdConnectSessionStatus


AdConnectSessionParams = TypedDict(
    "AdConnectSessionParams",
    {
        "connectUrl": "str",
        "expiresAt": "str",
        "id": "str",
        "network": "AdNetwork",
        "status": "AdConnectSessionStatus",
    },
)
