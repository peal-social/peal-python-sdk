from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .attribution_window import AttributionWindow
from .ad_network import AdNetwork

PaidAdDailyMetricScope = typing.Union[typing.Literal["paid"], typing.Any]


class PaidAdDailyMetric(BaseModel):
    """Strictly paid ad daily metric row with explicit attribution window, ISO-4217 currency minor units, and optional organic post correlation.

    :param ad_account_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type ad_account_id: str
    :param ad_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type ad_id: str
    :param ad_set_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type ad_set_id: str
    :param attribution_window: Explicit paid-ads attribution window attached to every synced performance row so paid and organic metrics are never conflated (`28d_click` retained for persisted decode compatibility).
    :type attribution_window: AttributionWindow
    :param campaign_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type campaign_id: str
    :param clicks: clicks
    :type clicks: int
    :param conversion_action: conversion_action
    :type conversion_action: str
    :param conversion_value_minor_units: conversion_value_minor_units
    :type conversion_value_minor_units: int
    :param conversions: conversions
    :type conversions: float
    :param cpc_minor_units: cpc_minor_units
    :type cpc_minor_units: int
    :param cpm_minor_units: cpm_minor_units
    :type cpm_minor_units: int
    :param ctr: ctr
    :type ctr: float
    :param currency: ISO-4217 3-letter currency code for connected external ad accounts.
    :type currency: str
    :param day: day
    :type day: str
    :param delta_seq: delta_seq, defaults to None
    :type delta_seq: int, optional
    :param impressions: impressions
    :type impressions: int
    :param is_finalized: is_finalized
    :type is_finalized: bool
    :param linked_post_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type linked_post_id: str
    :param native_boost_post_ref: native_boost_post_ref
    :type native_boost_post_ref: str
    :param network: The ad network.
    :type network: AdNetwork
    :param organization_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type organization_id: str
    :param profile_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type profile_id: str
    :param reach: reach
    :type reach: int
    :param roas: roas
    :type roas: float
    :param scope: scope
    :type scope: PaidAdDailyMetricScope
    :param spend_minor_units: spend_minor_units
    :type spend_minor_units: int
    :param synced_at: synced_at
    :type synced_at: str
    """

    ad_account_id: str = Field(
        validation_alias="adAccountId",
        serialization_alias="adAccountId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    ad_id: Optional[str] = Field(validation_alias="adId", serialization_alias="adId")
    ad_set_id: Optional[str] = Field(
        validation_alias="adSetId", serialization_alias="adSetId"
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
    conversion_value_minor_units: Optional[int] = Field(
        validation_alias="conversionValueMinorUnits",
        serialization_alias="conversionValueMinorUnits",
    )
    conversions: float
    cpc_minor_units: Optional[int] = Field(
        validation_alias="cpcMinorUnits", serialization_alias="cpcMinorUnits"
    )
    cpm_minor_units: Optional[int] = Field(
        validation_alias="cpmMinorUnits", serialization_alias="cpmMinorUnits"
    )
    ctr: Optional[float]
    currency: str = Field(
        description="ISO-4217 3-letter currency code for connected external ad accounts."
    )
    day: str
    delta_seq: Optional[int] = Field(
        validation_alias="deltaSeq", serialization_alias="deltaSeq", default=None
    )
    impressions: int
    is_finalized: bool = Field(
        validation_alias="isFinalized", serialization_alias="isFinalized"
    )
    linked_post_id: Optional[str] = Field(
        validation_alias="linkedPostId", serialization_alias="linkedPostId"
    )
    native_boost_post_ref: Optional[str] = Field(
        validation_alias="nativeBoostPostRef", serialization_alias="nativeBoostPostRef"
    )
    network: AdNetwork = Field(description="The ad network.")
    organization_id: str = Field(
        validation_alias="organizationId",
        serialization_alias="organizationId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    profile_id: Optional[str] = Field(
        validation_alias="profileId", serialization_alias="profileId"
    )
    reach: Optional[int]
    roas: Optional[float]
    scope: PaidAdDailyMetricScope = Field(default="paid")
    spend_minor_units: int = Field(
        validation_alias="spendMinorUnits", serialization_alias="spendMinorUnits"
    )
    synced_at: str = Field(validation_alias="syncedAt", serialization_alias="syncedAt")
