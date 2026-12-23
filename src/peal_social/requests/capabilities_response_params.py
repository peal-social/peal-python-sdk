from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import CapabilitiesResponseMode
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .capabilities_response_ads_params import CapabilitiesResponseAdsParams
    from .capabilities_response_social_params import CapabilitiesResponseSocialParams

CapabilitiesResponseParams = TypedDict(
    "CapabilitiesResponseParams",
    {
        "ads": "CapabilitiesResponseAdsParams",
        "mode": "CapabilitiesResponseMode",
        "posthogConfigured": "bool",
        "selfHostFailOpenApplied": "bool",
        "social": "CapabilitiesResponseSocialParams",
    },
)
