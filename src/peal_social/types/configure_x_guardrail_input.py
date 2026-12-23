from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .x_billing_mode import XBillingMode


class ConfigureXGuardrailInput(BaseModel):
    """ConfigureXGuardrailInput

    :param mode: How a workspace handles X API publishing costs beyond its included monthly standard-post allowance.
    :type mode: XBillingMode
    :param monthly_cap_cents: monthly_cap_cents
    :type monthly_cap_cents: int
    :param workspace_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type workspace_id: str
    """

    mode: XBillingMode = Field(
        description="How a workspace handles X API publishing costs beyond its included monthly standard-post allowance."
    )
    monthly_cap_cents: int = Field(
        validation_alias="monthlyCapCents", serialization_alias="monthlyCapCents"
    )
    workspace_id: str = Field(
        validation_alias="workspaceId",
        serialization_alias="workspaceId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
