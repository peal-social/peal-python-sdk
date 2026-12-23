from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .ad_network import AdNetwork
from .social_platform import SocialPlatform


class CreateConnectLinkInput(BaseModel):
    """CreateConnectLinkInput

    :param allowed_ad_networks: allowed_ad_networks
    :type allowed_ad_networks: List[AdNetwork]
    :param allowed_platforms: allowed_platforms
    :type allowed_platforms: List[SocialPlatform]
    :param connect_link_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type connect_link_id: str
    :param expires_at: expires_at
    :type expires_at: str
    :param label: label
    :type label: str
    :param max_uses: max_uses
    :type max_uses: int
    :param token_digest: token_digest
    :type token_digest: str
    :param workspace_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type workspace_id: str
    """

    allowed_ad_networks: List[AdNetwork] = Field(
        validation_alias="allowedAdNetworks", serialization_alias="allowedAdNetworks"
    )
    allowed_platforms: List[SocialPlatform] = Field(
        validation_alias="allowedPlatforms", serialization_alias="allowedPlatforms"
    )
    connect_link_id: str = Field(
        validation_alias="connectLinkId",
        serialization_alias="connectLinkId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    expires_at: str = Field(
        validation_alias="expiresAt", serialization_alias="expiresAt"
    )
    label: str
    max_uses: int = Field(validation_alias="maxUses", serialization_alias="maxUses")
    token_digest: str = Field(
        validation_alias="tokenDigest", serialization_alias="tokenDigest"
    )
    workspace_id: str = Field(
        validation_alias="workspaceId",
        serialization_alias="workspaceId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
