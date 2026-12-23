from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import CredentialsMode
from ..types import PlatformCapabilityState


SocialPlatformCapabilityParams = TypedDict(
    "SocialPlatformCapabilityParams",
    {
        "analyticsOptInDefault": "NotRequired[bool]",
        "apiVersion": "str",
        "credentialsModesSupported": "List[CredentialsMode]",
        "flagState": "PlatformCapabilityState",
        "requiresHumanApprovalOnApiPublish": "NotRequired[bool]",
    },
)
