from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .social_platform_capability_params import SocialPlatformCapabilityParams

CapabilitiesResponseSocialParams = TypedDict(
    "CapabilitiesResponseSocialParams",
    {
        "bluesky": "SocialPlatformCapabilityParams",
        "facebook": "SocialPlatformCapabilityParams",
        "instagram": "SocialPlatformCapabilityParams",
        "linkedin": "SocialPlatformCapabilityParams",
        "threads": "SocialPlatformCapabilityParams",
        "tiktok": "SocialPlatformCapabilityParams",
        "x": "SocialPlatformCapabilityParams",
        "youtube": "SocialPlatformCapabilityParams",
    },
)
