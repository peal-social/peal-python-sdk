from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class RejectAdChangeInput(BaseModel):
    """RejectAdChangeInput

    :param proposal_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type proposal_id: str
    :param reason: reason
    :type reason: str
    :param workspace_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type workspace_id: str
    """

    proposal_id: str = Field(
        validation_alias="proposalId",
        serialization_alias="proposalId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    reason: str
    workspace_id: str = Field(
        validation_alias="workspaceId",
        serialization_alias="workspaceId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
