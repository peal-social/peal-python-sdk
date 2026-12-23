from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class SetXAnalyticsOptInInput(BaseModel):
    """SetXAnalyticsOptInInput

    :param enabled: enabled
    :type enabled: bool
    :param social_account_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type social_account_id: str
    :param workspace_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type workspace_id: str
    """

    enabled: bool
    social_account_id: str = Field(
        validation_alias="socialAccountId",
        serialization_alias="socialAccountId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    workspace_id: str = Field(
        validation_alias="workspaceId",
        serialization_alias="workspaceId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
