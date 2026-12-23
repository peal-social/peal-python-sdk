from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .ad_change_kind import AdChangeKind
from .ad_network import AdNetwork


class ProposeAdChangeInput(BaseModel):
    """ProposeAdChangeInput

    :param ad_account_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type ad_account_id: str
    :param campaign_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type campaign_id: str
    :param current_value: current_value
    :type current_value: str
    :param estimated_daily_spend_delta_cents: estimated_daily_spend_delta_cents
    :type estimated_daily_spend_delta_cents: int
    :param field: field
    :type field: str
    :param kind: Type of ad change proposed in the human-approved Change Sheet.
    :type kind: AdChangeKind
    :param linked_post_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type linked_post_id: str
    :param network: The ad network.
    :type network: AdNetwork
    :param proposal_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type proposal_id: str
    :param proposed_daily_budget_cents: proposed_daily_budget_cents
    :type proposed_daily_budget_cents: int
    :param proposed_value: proposed_value
    :type proposed_value: str
    :param rationale: rationale
    :type rationale: str
    :param target_ref: target_ref
    :type target_ref: str
    :param workspace_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type workspace_id: str
    """

    ad_account_id: str = Field(
        validation_alias="adAccountId",
        serialization_alias="adAccountId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    campaign_id: Optional[str] = Field(
        validation_alias="campaignId", serialization_alias="campaignId"
    )
    current_value: str = Field(
        validation_alias="currentValue", serialization_alias="currentValue"
    )
    estimated_daily_spend_delta_cents: int = Field(
        validation_alias="estimatedDailySpendDeltaCents",
        serialization_alias="estimatedDailySpendDeltaCents",
    )
    field: str
    kind: AdChangeKind = Field(
        description="Type of ad change proposed in the human-approved Change Sheet."
    )
    linked_post_id: Optional[str] = Field(
        validation_alias="linkedPostId", serialization_alias="linkedPostId"
    )
    network: AdNetwork = Field(description="The ad network.")
    proposal_id: str = Field(
        validation_alias="proposalId",
        serialization_alias="proposalId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    proposed_daily_budget_cents: int = Field(
        validation_alias="proposedDailyBudgetCents",
        serialization_alias="proposedDailyBudgetCents",
    )
    proposed_value: str = Field(
        validation_alias="proposedValue", serialization_alias="proposedValue"
    )
    rationale: str
    target_ref: str = Field(
        validation_alias="targetRef", serialization_alias="targetRef"
    )
    workspace_id: str = Field(
        validation_alias="workspaceId",
        serialization_alias="workspaceId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
