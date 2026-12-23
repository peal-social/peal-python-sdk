from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .ad_change_kind import AdChangeKind
from .ad_network import AdNetwork


class ProposeChangeSheetRequest(BaseModel):
    """Agent or team member Change Sheet proposal (always created in `pendingApproval`, never self-approved).

    :param ad_account_id: ad_account_id
    :type ad_account_id: str
    :param currency: ISO-4217 3-letter currency code for connected external ad accounts.
    :type currency: str
    :param current_daily_budget_minor_units: current_daily_budget_minor_units, defaults to None
    :type current_daily_budget_minor_units: int, optional
    :param current_value: current_value
    :type current_value: str
    :param field: field
    :type field: str
    :param kind: Type of ad change proposed in the human-approved Change Sheet.
    :type kind: AdChangeKind
    :param network: The ad network.
    :type network: AdNetwork
    :param proposed_daily_budget_minor_units: proposed_daily_budget_minor_units, defaults to None
    :type proposed_daily_budget_minor_units: int, optional
    :param proposed_value: proposed_value
    :type proposed_value: str
    :param rationale: rationale
    :type rationale: str
    :param target_ref: target_ref
    :type target_ref: str
    """

    ad_account_id: str = Field(
        validation_alias="adAccountId", serialization_alias="adAccountId"
    )
    currency: str = Field(
        description="ISO-4217 3-letter currency code for connected external ad accounts."
    )
    current_daily_budget_minor_units: Optional[int] = Field(
        validation_alias="currentDailyBudgetMinorUnits",
        serialization_alias="currentDailyBudgetMinorUnits",
        default=None,
    )
    current_value: str = Field(
        validation_alias="currentValue", serialization_alias="currentValue"
    )
    field: str
    kind: AdChangeKind = Field(
        description="Type of ad change proposed in the human-approved Change Sheet."
    )
    network: AdNetwork = Field(description="The ad network.")
    proposed_daily_budget_minor_units: Optional[int] = Field(
        validation_alias="proposedDailyBudgetMinorUnits",
        serialization_alias="proposedDailyBudgetMinorUnits",
        default=None,
    )
    proposed_value: str = Field(
        validation_alias="proposedValue", serialization_alias="proposedValue"
    )
    rationale: str
    target_ref: str = Field(
        validation_alias="targetRef", serialization_alias="targetRef"
    )
