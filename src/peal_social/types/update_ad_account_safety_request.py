from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class UpdateAdAccountSafetyRequest(BaseModel):
    """Human-owner safety ceiling configuration for a connected ad account in its native ISO-4217 currency.

    :param currency: ISO-4217 3-letter currency code for connected external ad accounts.
    :type currency: str
    :param daily_budget_cap_minor_units: daily_budget_cap_minor_units
    :type daily_budget_cap_minor_units: int
    :param enable_writes: enable_writes
    :type enable_writes: bool
    :param learning_phase_warn_delta_pct: learning_phase_warn_delta_pct, defaults to None
    :type learning_phase_warn_delta_pct: int, optional
    :param max24h_budget_delta_pct: max24h_budget_delta_pct, defaults to None
    :type max24h_budget_delta_pct: int, optional
    :param max_campaigns_created_per24h: max_campaigns_created_per24h, defaults to None
    :type max_campaigns_created_per24h: int, optional
    :param monthly_spend_ceiling_minor_units: monthly_spend_ceiling_minor_units
    :type monthly_spend_ceiling_minor_units: int
    """

    currency: str = Field(
        description="ISO-4217 3-letter currency code for connected external ad accounts."
    )
    daily_budget_cap_minor_units: int = Field(
        validation_alias="dailyBudgetCapMinorUnits",
        serialization_alias="dailyBudgetCapMinorUnits",
    )
    enable_writes: bool = Field(
        validation_alias="enableWrites", serialization_alias="enableWrites"
    )
    learning_phase_warn_delta_pct: Optional[int] = Field(
        validation_alias="learningPhaseWarnDeltaPct",
        serialization_alias="learningPhaseWarnDeltaPct",
        default=None,
    )
    max24h_budget_delta_pct: Optional[int] = Field(
        validation_alias="max24hBudgetDeltaPct",
        serialization_alias="max24hBudgetDeltaPct",
        default=None,
    )
    max_campaigns_created_per24h: Optional[int] = Field(
        validation_alias="maxCampaignsCreatedPer24h",
        serialization_alias="maxCampaignsCreatedPer24h",
        default=None,
    )
    monthly_spend_ceiling_minor_units: int = Field(
        validation_alias="monthlySpendCeilingMinorUnits",
        serialization_alias="monthlySpendCeilingMinorUnits",
    )
