from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

AdSpendCeilingExceededEncodedTag = typing.Union[
    typing.Literal["AdSpendCeilingExceeded"], typing.Any
]


class AdSpendCeilingExceededEncoded(BaseModel):
    """AdSpendCeilingExceededEncoded

    :param tag: tag
    :type tag: AdSpendCeilingExceededEncodedTag
    :param daily_budget_cap_cents: daily_budget_cap_cents
    :type daily_budget_cap_cents: int
    :param monthly_spend_ceiling_cents: monthly_spend_ceiling_cents
    :type monthly_spend_ceiling_cents: int
    :param proposed_daily_budget_cents: proposed_daily_budget_cents
    :type proposed_daily_budget_cents: int
    """

    tag: AdSpendCeilingExceededEncodedTag = Field(
        validation_alias="_tag",
        serialization_alias="_tag",
        default="AdSpendCeilingExceeded",
    )
    daily_budget_cap_cents: int = Field(
        validation_alias="dailyBudgetCapCents",
        serialization_alias="dailyBudgetCapCents",
    )
    monthly_spend_ceiling_cents: int = Field(
        validation_alias="monthlySpendCeilingCents",
        serialization_alias="monthlySpendCeilingCents",
    )
    proposed_daily_budget_cents: int = Field(
        validation_alias="proposedDailyBudgetCents",
        serialization_alias="proposedDailyBudgetCents",
    )
