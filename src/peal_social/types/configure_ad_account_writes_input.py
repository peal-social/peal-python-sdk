from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class ConfigureAdAccountWritesInput(BaseModel):
    """ConfigureAdAccountWritesInput

    :param ad_account_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type ad_account_id: str
    :param currency: ISO-4217 3-letter currency code for connected external ad accounts., defaults to None
    :type currency: str, optional
    :param daily_budget_cap_cents: daily_budget_cap_cents
    :type daily_budget_cap_cents: int
    :param enable_writes: enable_writes
    :type enable_writes: bool
    :param monthly_spend_ceiling_cents: monthly_spend_ceiling_cents
    :type monthly_spend_ceiling_cents: int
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
    daily_budget_cap_cents: int = Field(
        validation_alias="dailyBudgetCapCents",
        serialization_alias="dailyBudgetCapCents",
    )
    enable_writes: bool = Field(
        validation_alias="enableWrites", serialization_alias="enableWrites"
    )
    monthly_spend_ceiling_cents: int = Field(
        validation_alias="monthlySpendCeilingCents",
        serialization_alias="monthlySpendCeilingCents",
    )
    workspace_id: str = Field(
        validation_alias="workspaceId",
        serialization_alias="workspaceId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
