from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import PlatformCapabilityState
from ..types import AdNetworkCapabilityPausedByDefault


AdNetworkCapabilityParams = TypedDict(
    "AdNetworkCapabilityParams",
    {
        "apiVersion": "str",
        "developerTokenRequired": "NotRequired[bool]",
        "flagState": "PlatformCapabilityState",
        "nativeDryRun": "bool",
        "pausedByDefault": "AdNetworkCapabilityPausedByDefault",
        "reason": "NotRequired[str]",
    },
)
