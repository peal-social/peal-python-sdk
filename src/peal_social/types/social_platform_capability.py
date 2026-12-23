from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .credentials_mode import CredentialsMode
from .platform_capability_state import PlatformCapabilityState


class SocialPlatformCapability(BaseModel):
    """Live capability status, API version, and credential modes for a social platform.

    :param analytics_opt_in_default: analytics_opt_in_default, defaults to None
    :type analytics_opt_in_default: bool, optional
    :param api_version: api_version
    :type api_version: str
    :param credentials_modes_supported: credentials_modes_supported
    :type credentials_modes_supported: List[CredentialsMode]
    :param flag_state: Platform availability state: `ga_cloud`, `beta_testers`, `byo_only` (bring-your-own OAuth app), or `disabled`.
    :type flag_state: PlatformCapabilityState
    :param requires_human_approval_on_api_publish: requires_human_approval_on_api_publish, defaults to None
    :type requires_human_approval_on_api_publish: bool, optional
    """

    analytics_opt_in_default: Optional[bool] = Field(
        validation_alias="analyticsOptInDefault",
        serialization_alias="analyticsOptInDefault",
        default=None,
    )
    api_version: str = Field(
        validation_alias="apiVersion", serialization_alias="apiVersion"
    )
    credentials_modes_supported: List[CredentialsMode] = Field(
        validation_alias="credentialsModesSupported",
        serialization_alias="credentialsModesSupported",
    )
    flag_state: PlatformCapabilityState = Field(
        validation_alias="flagState",
        serialization_alias="flagState",
        description="Platform availability state: `ga_cloud`, `beta_testers`, `byo_only` (bring-your-own OAuth app), or `disabled`.",
    )
    requires_human_approval_on_api_publish: Optional[bool] = Field(
        validation_alias="requiresHumanApprovalOnApiPublish",
        serialization_alias="requiresHumanApprovalOnApiPublish",
        default=None,
    )
