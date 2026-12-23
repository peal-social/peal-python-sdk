from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .social_login_kind import SocialLoginKind
from .social_platform import SocialPlatform


class GetConnectionsResponseConnectLinksValue(BaseModel):
    """GetConnectionsResponseConnectLinksValue

    :param expires_at: expires_at
    :type expires_at: str
    :param label: label
    :type label: str
    :param max_uses: max_uses
    :type max_uses: int
    :param uses: uses
    :type uses: int
    """

    expires_at: str = Field(
        validation_alias="expiresAt", serialization_alias="expiresAt"
    )
    label: str
    max_uses: int = Field(validation_alias="maxUses", serialization_alias="maxUses")
    uses: int


GetConnectionsResponseConnectionsValueStatus = typing.Union[
    typing.Literal["active", "expiringSoon", "needsReconnect", "disconnected"],
    typing.Any,
]


class GetConnectionsResponseConnectionsValue(BaseModel):
    """GetConnectionsResponseConnectionsValue

    :param display_name: display_name
    :type display_name: str
    :param handle: handle
    :type handle: str
    :param login_kind: login_kind, defaults to None
    :type login_kind: SocialLoginKind, optional
    :param platform: One of the 8 social publishing networks natively supported by Peal.
    :type platform: SocialPlatform
    :param profile_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens, defaults to None
    :type profile_id: str, optional
    :param status: status
    :type status: GetConnectionsResponseConnectionsValueStatus
    :param token_expires_at: token_expires_at
    :type token_expires_at: str
    :param x_analytics_opt_in: x_analytics_opt_in
    :type x_analytics_opt_in: bool
    """

    display_name: str = Field(
        validation_alias="displayName", serialization_alias="displayName"
    )
    handle: str
    login_kind: Optional[SocialLoginKind] = Field(
        validation_alias="loginKind", serialization_alias="loginKind", default=None
    )
    platform: SocialPlatform = Field(
        description="One of the 8 social publishing networks natively supported by Peal."
    )
    profile_id: Optional[str] = Field(
        validation_alias="profileId",
        serialization_alias="profileId",
        default=None,
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    status: GetConnectionsResponseConnectionsValueStatus
    token_expires_at: Optional[str] = Field(
        validation_alias="tokenExpiresAt", serialization_alias="tokenExpiresAt"
    )
    x_analytics_opt_in: bool = Field(
        validation_alias="xAnalyticsOptIn", serialization_alias="xAnalyticsOptIn"
    )


class GetConnectionsResponse(BaseModel):
    """GetConnectionsResponse

    :param connect_links: connect_links
    :type connect_links: Dict[str, GetConnectionsResponseConnectLinksValue]
    :param connections: connections
    :type connections: Dict[str, GetConnectionsResponseConnectionsValue]
    """

    connect_links: Dict[str, GetConnectionsResponseConnectLinksValue] = Field(
        validation_alias="connectLinks", serialization_alias="connectLinks"
    )
    connections: Dict[str, GetConnectionsResponseConnectionsValue]
