from __future__ import annotations
from enum import Enum
from pydantic import Field
from typing import Optional
from typing import Any
from typing import cast as _typing_cast
from .utils.base_model import BaseModel
from .platform_capability_state import PlatformCapabilityState


class AdNetworkCapabilityPausedByDefault(Enum):
    """An enumeration representing different categories.

    :cvar TRUE: True
    :vartype TRUE: str
    """

    TRUE = True

    @staticmethod
    def list():
        """Lists all enum values.

        :return: A list of all enum values.
        :rtype: list
        """
        return list(
            map(
                lambda x: x.value,
                AdNetworkCapabilityPausedByDefault._member_map_.values(),
            )
        )


class AdNetworkCapability(BaseModel):
    """Live capability status, API version, and safety defaults for a paid ad network.

    :param api_version: api_version
    :type api_version: str
    :param developer_token_required: developer_token_required, defaults to None
    :type developer_token_required: bool, optional
    :param flag_state: Platform availability state: `ga_cloud`, `beta_testers`, `byo_only` (bring-your-own OAuth app), or `disabled`.
    :type flag_state: PlatformCapabilityState
    :param native_dry_run: native_dry_run
    :type native_dry_run: bool
    :param paused_by_default: paused_by_default
    :type paused_by_default: AdNetworkCapabilityPausedByDefault
    :param reason: reason, defaults to None
    :type reason: str, optional
    """

    api_version: str = Field(
        validation_alias="apiVersion", serialization_alias="apiVersion"
    )
    developer_token_required: Optional[bool] = Field(
        validation_alias="developerTokenRequired",
        serialization_alias="developerTokenRequired",
        default=None,
    )
    flag_state: PlatformCapabilityState = Field(
        validation_alias="flagState",
        serialization_alias="flagState",
        description="Platform availability state: `ga_cloud`, `beta_testers`, `byo_only` (bring-your-own OAuth app), or `disabled`.",
    )
    native_dry_run: bool = Field(
        validation_alias="nativeDryRun", serialization_alias="nativeDryRun"
    )
    paused_by_default: AdNetworkCapabilityPausedByDefault = Field(
        validation_alias="pausedByDefault",
        serialization_alias="pausedByDefault",
        default=_typing_cast("AdNetworkCapabilityPausedByDefault", True),
    )
    reason: Optional[str] = Field(default=None)
