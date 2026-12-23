from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class CancelSubscriptionInput(BaseModel):
    """CancelSubscriptionInput

    :param cancel_immediately: cancel_immediately
    :type cancel_immediately: bool
    :param workspace_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type workspace_id: str
    """

    cancel_immediately: bool = Field(
        validation_alias="cancelImmediately", serialization_alias="cancelImmediately"
    )
    workspace_id: str = Field(
        validation_alias="workspaceId",
        serialization_alias="workspaceId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
