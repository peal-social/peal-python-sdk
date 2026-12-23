from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class ApproveAdChangeInput(BaseModel):
    """ApproveAdChangeInput

    :param ad_account_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type ad_account_id: str
    :param proposal_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type proposal_id: str
    :param remaining_days_in_month: remaining_days_in_month, defaults to None
    :type remaining_days_in_month: int, optional
    :param workspace_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type workspace_id: str
    """

    ad_account_id: str = Field(
        validation_alias="adAccountId",
        serialization_alias="adAccountId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    proposal_id: str = Field(
        validation_alias="proposalId",
        serialization_alias="proposalId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    remaining_days_in_month: Optional[int] = Field(
        validation_alias="remainingDaysInMonth",
        serialization_alias="remainingDaysInMonth",
        default=None,
    )
    workspace_id: str = Field(
        validation_alias="workspaceId",
        serialization_alias="workspaceId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
