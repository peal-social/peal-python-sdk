from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class AdSpendCeiling(BaseModel):
    """Owner-set hard daily and monthly spend caps and delta guardrails on an ad account.

    :param currency: ISO-4217 3-letter currency code for connected external ad accounts.
    :type currency: str
    :param daily_budget_cap_cents: daily_budget_cap_cents
    :type daily_budget_cap_cents: int
    :param learning_phase_warn_delta_pct: learning_phase_warn_delta_pct, defaults to None
    :type learning_phase_warn_delta_pct: int, optional
    :param max24h_budget_delta_pct: max24h_budget_delta_pct, defaults to None
    :type max24h_budget_delta_pct: int, optional
    :param max_campaigns_created_per24h: max_campaigns_created_per24h, defaults to None
    :type max_campaigns_created_per24h: int, optional
    :param monthly_spend_ceiling_cents: monthly_spend_ceiling_cents
    :type monthly_spend_ceiling_cents: int
    """

    currency: str = Field(
        description="ISO-4217 3-letter currency code for connected external ad accounts."
    )
    daily_budget_cap_cents: int = Field(
        validation_alias="dailyBudgetCapCents",
        serialization_alias="dailyBudgetCapCents",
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
    monthly_spend_ceiling_cents: int = Field(
        validation_alias="monthlySpendCeilingCents",
        serialization_alias="monthlySpendCeilingCents",
    )
