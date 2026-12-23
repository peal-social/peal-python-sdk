from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .attribution_window import AttributionWindow
from .ad_network import AdNetwork


class AdPerformanceRow(BaseModel):
    """Synced paid ad campaign metrics with explicit attribution window and conversion action metadata.

    :param ad_account_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type ad_account_id: str
    :param attribution_window: Explicit paid-ads attribution window attached to every synced performance row so paid and organic metrics are never conflated (`28d_click` retained for persisted decode compatibility).
    :type attribution_window: AttributionWindow
    :param campaign_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type campaign_id: str
    :param clicks: clicks
    :type clicks: int
    :param conversion_action: conversion_action
    :type conversion_action: str
    :param conversions: conversions
    :type conversions: float
    :param currency: ISO-4217 3-letter currency code for connected external ad accounts.
    :type currency: str
    :param impressions: impressions
    :type impressions: int
    :param linked_post_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type linked_post_id: str
    :param network: The ad network.
    :type network: AdNetwork
    :param spend_cents: spend_cents
    :type spend_cents: int
    """

    ad_account_id: str = Field(
        validation_alias="adAccountId",
        serialization_alias="adAccountId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    attribution_window: AttributionWindow = Field(
        validation_alias="attributionWindow",
        serialization_alias="attributionWindow",
        description="Explicit paid-ads attribution window attached to every synced performance row so paid and organic metrics are never conflated (`28d_click` retained for persisted decode compatibility).",
    )
    campaign_id: str = Field(
        validation_alias="campaignId",
        serialization_alias="campaignId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    clicks: int
    conversion_action: str = Field(
        validation_alias="conversionAction", serialization_alias="conversionAction"
    )
    conversions: float
    currency: str = Field(
        description="ISO-4217 3-letter currency code for connected external ad accounts."
    )
    impressions: int
    linked_post_id: Optional[str] = Field(
        validation_alias="linkedPostId", serialization_alias="linkedPostId"
    )
    network: AdNetwork = Field(description="The ad network.")
    spend_cents: int = Field(
        validation_alias="spendCents", serialization_alias="spendCents"
    )
