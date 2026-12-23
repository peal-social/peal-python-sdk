from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .ad_change_kind import AdChangeKind
from .ad_network import AdNetwork
from .ad_change_status import AdChangeStatus

AdChangeSheetProposedByKind = typing.Union[
    typing.Literal["member", "agent"], typing.Any
]


class AdChangeSheet(BaseModel):
    """Paid ads Change Sheet with structured diff, learning-phase flag, and audit trail.

    :param ad_account_id: ad_account_id
    :type ad_account_id: str
    :param approved_by: approved_by
    :type approved_by: str
    :param budget_delta_pct: budget_delta_pct
    :type budget_delta_pct: float
    :param created_at: created_at
    :type created_at: str
    :param currency: ISO-4217 3-letter currency code for connected external ad accounts.
    :type currency: str
    :param current_value: current_value
    :type current_value: str
    :param field: field
    :type field: str
    :param id: id
    :type id: str
    :param kind: Type of ad change proposed in the human-approved Change Sheet.
    :type kind: AdChangeKind
    :param learning_phase_warning: learning_phase_warning
    :type learning_phase_warning: bool
    :param network: The ad network.
    :type network: AdNetwork
    :param proposed_by: proposed_by
    :type proposed_by: str
    :param proposed_by_kind: proposed_by_kind
    :type proposed_by_kind: AdChangeSheetProposedByKind
    :param proposed_value: proposed_value
    :type proposed_value: str
    :param rationale: rationale
    :type rationale: str
    :param status: Lifecycle state of a Change Sheet proposal.
    :type status: AdChangeStatus
    :param target_ref: target_ref
    :type target_ref: str
    """

    ad_account_id: str = Field(
        validation_alias="adAccountId", serialization_alias="adAccountId"
    )
    approved_by: Optional[str] = Field(
        validation_alias="approvedBy", serialization_alias="approvedBy"
    )
    budget_delta_pct: Optional[float] = Field(
        validation_alias="budgetDeltaPct", serialization_alias="budgetDeltaPct"
    )
    created_at: str = Field(
        validation_alias="createdAt", serialization_alias="createdAt"
    )
    currency: str = Field(
        description="ISO-4217 3-letter currency code for connected external ad accounts."
    )
    current_value: str = Field(
        validation_alias="currentValue", serialization_alias="currentValue"
    )
    field: str
    id: str
    kind: AdChangeKind = Field(
        description="Type of ad change proposed in the human-approved Change Sheet."
    )
    learning_phase_warning: bool = Field(
        validation_alias="learningPhaseWarning",
        serialization_alias="learningPhaseWarning",
    )
    network: AdNetwork = Field(description="The ad network.")
    proposed_by: str = Field(
        validation_alias="proposedBy", serialization_alias="proposedBy"
    )
    proposed_by_kind: AdChangeSheetProposedByKind = Field(
        validation_alias="proposedByKind", serialization_alias="proposedByKind"
    )
    proposed_value: str = Field(
        validation_alias="proposedValue", serialization_alias="proposedValue"
    )
    rationale: str
    status: AdChangeStatus = Field(
        description="Lifecycle state of a Change Sheet proposal."
    )
    target_ref: str = Field(
        validation_alias="targetRef", serialization_alias="targetRef"
    )
