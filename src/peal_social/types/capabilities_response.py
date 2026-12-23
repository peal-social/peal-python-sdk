from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .ad_network_capability import AdNetworkCapability
from .social_platform_capability import SocialPlatformCapability


class CapabilitiesResponseAds(BaseModel):
    """CapabilitiesResponseAds

    :param google: Live capability status, API version, and safety defaults for a paid ad network.
    :type google: AdNetworkCapability
    :param meta: Live capability status, API version, and safety defaults for a paid ad network.
    :type meta: AdNetworkCapability
    :param tiktok: Live capability status, API version, and safety defaults for a paid ad network.
    :type tiktok: AdNetworkCapability
    :param x: Live capability status, API version, and safety defaults for a paid ad network.
    :type x: AdNetworkCapability
    """

    google: AdNetworkCapability = Field(
        description="Live capability status, API version, and safety defaults for a paid ad network."
    )
    meta: AdNetworkCapability = Field(
        description="Live capability status, API version, and safety defaults for a paid ad network."
    )
    tiktok: AdNetworkCapability = Field(
        description="Live capability status, API version, and safety defaults for a paid ad network."
    )
    x: AdNetworkCapability = Field(
        description="Live capability status, API version, and safety defaults for a paid ad network."
    )


CapabilitiesResponseMode = typing.Union[
    typing.Literal["cloud", "self_hosted"], typing.Any
]


class CapabilitiesResponseSocial(BaseModel):
    """CapabilitiesResponseSocial

    :param bluesky: Live capability status, API version, and credential modes for a social platform.
    :type bluesky: SocialPlatformCapability
    :param facebook: Live capability status, API version, and credential modes for a social platform.
    :type facebook: SocialPlatformCapability
    :param instagram: Live capability status, API version, and credential modes for a social platform.
    :type instagram: SocialPlatformCapability
    :param linkedin: Live capability status, API version, and credential modes for a social platform.
    :type linkedin: SocialPlatformCapability
    :param threads: Live capability status, API version, and credential modes for a social platform.
    :type threads: SocialPlatformCapability
    :param tiktok: Live capability status, API version, and credential modes for a social platform.
    :type tiktok: SocialPlatformCapability
    :param x: Live capability status, API version, and credential modes for a social platform.
    :type x: SocialPlatformCapability
    :param youtube: Live capability status, API version, and credential modes for a social platform.
    :type youtube: SocialPlatformCapability
    """

    bluesky: SocialPlatformCapability = Field(
        description="Live capability status, API version, and credential modes for a social platform."
    )
    facebook: SocialPlatformCapability = Field(
        description="Live capability status, API version, and credential modes for a social platform."
    )
    instagram: SocialPlatformCapability = Field(
        description="Live capability status, API version, and credential modes for a social platform."
    )
    linkedin: SocialPlatformCapability = Field(
        description="Live capability status, API version, and credential modes for a social platform."
    )
    threads: SocialPlatformCapability = Field(
        description="Live capability status, API version, and credential modes for a social platform."
    )
    tiktok: SocialPlatformCapability = Field(
        description="Live capability status, API version, and credential modes for a social platform."
    )
    x: SocialPlatformCapability = Field(
        description="Live capability status, API version, and credential modes for a social platform."
    )
    youtube: SocialPlatformCapability = Field(
        description="Live capability status, API version, and credential modes for a social platform."
    )


class CapabilitiesResponse(BaseModel):
    """Live per-platform capability flags (Cloud PostHog fail-closed; self-host fail-open except gated X Ads).

    :param ads: ads
    :type ads: CapabilitiesResponseAds
    :param mode: mode
    :type mode: CapabilitiesResponseMode
    :param posthog_configured: posthog_configured
    :type posthog_configured: bool
    :param self_host_fail_open_applied: self_host_fail_open_applied
    :type self_host_fail_open_applied: bool
    :param social: social
    :type social: CapabilitiesResponseSocial
    """

    ads: CapabilitiesResponseAds
    mode: CapabilitiesResponseMode
    posthog_configured: bool = Field(
        validation_alias="posthogConfigured", serialization_alias="posthogConfigured"
    )
    self_host_fail_open_applied: bool = Field(
        validation_alias="selfHostFailOpenApplied",
        serialization_alias="selfHostFailOpenApplied",
    )
    social: CapabilitiesResponseSocial
