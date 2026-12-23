from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .attribution_window import AttributionWindow
from .ad_network import AdNetwork


class ConnectAdAccountInput(BaseModel):
    """ConnectAdAccountInput

    :param ad_account_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type ad_account_id: str
    :param currency: ISO-4217 3-letter currency code for connected external ad accounts., defaults to None
    :type currency: str, optional
    :param default_attribution_window: Explicit paid-ads attribution window attached to every synced performance row so paid and organic metrics are never conflated (`28d_click` retained for persisted decode compatibility).
    :type default_attribution_window: AttributionWindow
    :param display_name: display_name
    :type display_name: str
    :param external_account_id: external_account_id
    :type external_account_id: str
    :param network: The ad network.
    :type network: AdNetwork
    :param vault_ref: vault_ref
    :type vault_ref: str
    :param workspace_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type workspace_id: str
    """

    ad_account_id: str = Field(
        validation_alias="adAccountId",
        serialization_alias="adAccountId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    currency: Optional[str] = Field(
        default=None,
        description="ISO-4217 3-letter currency code for connected external ad accounts.",
    )
    default_attribution_window: AttributionWindow = Field(
        validation_alias="defaultAttributionWindow",
        serialization_alias="defaultAttributionWindow",
        description="Explicit paid-ads attribution window attached to every synced performance row so paid and organic metrics are never conflated (`28d_click` retained for persisted decode compatibility).",
    )
    display_name: str = Field(
        validation_alias="displayName", serialization_alias="displayName"
    )
    external_account_id: str = Field(
        validation_alias="externalAccountId", serialization_alias="externalAccountId"
    )
    network: AdNetwork = Field(description="The ad network.")
    vault_ref: str = Field(validation_alias="vaultRef", serialization_alias="vaultRef")
    workspace_id: str = Field(
        validation_alias="workspaceId",
        serialization_alias="workspaceId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
