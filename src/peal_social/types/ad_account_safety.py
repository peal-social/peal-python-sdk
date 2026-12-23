from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

AdAccountSafetyStatus = typing.Union[
    typing.Literal["connectedReadOnly", "writesApproved"], typing.Any
]


class AdAccountSafety(BaseModel):
    """Active spend ceilings and write-approval status for a connected ad account.

    :param ad_account_id: ad_account_id
    :type ad_account_id: str
    :param currency: ISO-4217 3-letter currency code for connected external ad accounts.
    :type currency: str
    :param daily_budget_cap_minor_units: daily_budget_cap_minor_units
    :type daily_budget_cap_minor_units: int
    :param enable_writes: enable_writes
    :type enable_writes: bool
    :param learning_phase_warn_delta_pct: learning_phase_warn_delta_pct
    :type learning_phase_warn_delta_pct: int
    :param max24h_budget_delta_pct: max24h_budget_delta_pct
    :type max24h_budget_delta_pct: int
    :param max_campaigns_created_per24h: max_campaigns_created_per24h
    :type max_campaigns_created_per24h: int
    :param monthly_spend_ceiling_minor_units: monthly_spend_ceiling_minor_units
    :type monthly_spend_ceiling_minor_units: int
    :param status: status
    :type status: AdAccountSafetyStatus
    """

    ad_account_id: str = Field(
        validation_alias="adAccountId", serialization_alias="adAccountId"
    )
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
    learning_phase_warn_delta_pct: int = Field(
        validation_alias="learningPhaseWarnDeltaPct",
        serialization_alias="learningPhaseWarnDeltaPct",
    )
    max24h_budget_delta_pct: int = Field(
        validation_alias="max24hBudgetDeltaPct",
        serialization_alias="max24hBudgetDeltaPct",
    )
    max_campaigns_created_per24h: int = Field(
        validation_alias="maxCampaignsCreatedPer24h",
        serialization_alias="maxCampaignsCreatedPer24h",
    )
    monthly_spend_ceiling_minor_units: int = Field(
        validation_alias="monthlySpendCeilingMinorUnits",
        serialization_alias="monthlySpendCeilingMinorUnits",
    )
    status: AdAccountSafetyStatus
