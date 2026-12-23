from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .ad_network_capability_params import AdNetworkCapabilityParams

CapabilitiesResponseAdsParams = TypedDict(
    "CapabilitiesResponseAdsParams",
    {
        "google": "AdNetworkCapabilityParams",
        "meta": "AdNetworkCapabilityParams",
        "tiktok": "AdNetworkCapabilityParams",
        "x": "AdNetworkCapabilityParams",
    },
)
