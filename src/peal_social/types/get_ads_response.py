from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .ad_spend_ceiling import AdSpendCeiling
from .ad_network import AdNetwork
from .ad_account_status import AdAccountStatus
from .ad_change_kind import AdChangeKind
from .ad_change_status import AdChangeStatus


class GetAdsResponseAccountsValue(BaseModel):
    """GetAdsResponseAccountsValue

    :param ceiling: Owner-set hard daily and monthly spend caps and delta guardrails on an ad account.
    :type ceiling: AdSpendCeiling
    :param committed_daily_budget_cents: committed_daily_budget_cents, defaults to None
    :type committed_daily_budget_cents: int, optional
    :param currency: ISO-4217 3-letter currency code for connected external ad accounts., defaults to None
    :type currency: str, optional
    :param current_month_spend_cents: current_month_spend_cents
    :type current_month_spend_cents: int
    :param display_name: display_name
    :type display_name: str
    :param network: The ad network.
    :type network: AdNetwork
    :param status: Operational and write-approval state of a connected ad account.
    :type status: AdAccountStatus
    """

    ceiling: AdSpendCeiling = Field(
        description="Owner-set hard daily and monthly spend caps and delta guardrails on an ad account."
    )
    committed_daily_budget_cents: Optional[int] = Field(
        validation_alias="committedDailyBudgetCents",
        serialization_alias="committedDailyBudgetCents",
        default=None,
    )
    currency: Optional[str] = Field(
        default=None,
        description="ISO-4217 3-letter currency code for connected external ad accounts.",
    )
    current_month_spend_cents: int = Field(
        validation_alias="currentMonthSpendCents",
        serialization_alias="currentMonthSpendCents",
    )
    display_name: str = Field(
        validation_alias="displayName", serialization_alias="displayName"
    )
    network: AdNetwork = Field(description="The ad network.")
    status: AdAccountStatus = Field(
        description="Operational and write-approval state of a connected ad account."
    )


class GetAdsResponseProposalsValue(BaseModel):
    """GetAdsResponseProposalsValue

    :param ad_account_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type ad_account_id: str
    :param approved_by: Opaque identifier using only ASCII letters, digits, underscores, and hyphens, defaults to None
    :type approved_by: str, optional
    :param current_value: current_value
    :type current_value: str
    :param estimated_daily_spend_delta_cents: estimated_daily_spend_delta_cents, defaults to None
    :type estimated_daily_spend_delta_cents: int, optional
    :param field: field
    :type field: str
    :param kind: Type of ad change proposed in the human-approved Change Sheet.
    :type kind: AdChangeKind
    :param live_verified_value: live_verified_value, defaults to None
    :type live_verified_value: str, optional
    :param network: The ad network.
    :type network: AdNetwork
    :param previous_value_snapshot: previous_value_snapshot, defaults to None
    :type previous_value_snapshot: str, optional
    :param proposed_daily_budget_cents: proposed_daily_budget_cents, defaults to None
    :type proposed_daily_budget_cents: int, optional
    :param proposed_value: proposed_value
    :type proposed_value: str
    :param rationale: rationale
    :type rationale: str
    :param status: Lifecycle state of a Change Sheet proposal.
    :type status: AdChangeStatus
    :param target_ref: target_ref, defaults to None
    :type target_ref: str, optional
    """

    ad_account_id: str = Field(
        validation_alias="adAccountId",
        serialization_alias="adAccountId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    approved_by: Optional[str] = Field(
        validation_alias="approvedBy", serialization_alias="approvedBy", default=None
    )
    current_value: str = Field(
        validation_alias="currentValue", serialization_alias="currentValue"
    )
    estimated_daily_spend_delta_cents: Optional[int] = Field(
        validation_alias="estimatedDailySpendDeltaCents",
        serialization_alias="estimatedDailySpendDeltaCents",
        default=None,
    )
    field: str
    kind: AdChangeKind = Field(
        description="Type of ad change proposed in the human-approved Change Sheet."
    )
    live_verified_value: Optional[str] = Field(
        validation_alias="liveVerifiedValue",
        serialization_alias="liveVerifiedValue",
        default=None,
    )
    network: AdNetwork = Field(description="The ad network.")
    previous_value_snapshot: Optional[str] = Field(
        validation_alias="previousValueSnapshot",
        serialization_alias="previousValueSnapshot",
        default=None,
    )
    proposed_daily_budget_cents: Optional[int] = Field(
        validation_alias="proposedDailyBudgetCents",
        serialization_alias="proposedDailyBudgetCents",
        default=None,
    )
    proposed_value: str = Field(
        validation_alias="proposedValue", serialization_alias="proposedValue"
    )
    rationale: str
    status: AdChangeStatus = Field(
        description="Lifecycle state of a Change Sheet proposal."
    )
    target_ref: Optional[str] = Field(
        validation_alias="targetRef", serialization_alias="targetRef", default=None
    )


class GetAdsResponse(BaseModel):
    """GetAdsResponse

    :param accounts: accounts
    :type accounts: Dict[str, GetAdsResponseAccountsValue]
    :param proposals: proposals
    :type proposals: Dict[str, GetAdsResponseProposalsValue]
    """

    accounts: Dict[str, GetAdsResponseAccountsValue]
    proposals: Dict[str, GetAdsResponseProposalsValue]
