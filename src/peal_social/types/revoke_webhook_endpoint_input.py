from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class RevokeWebhookEndpointInput(BaseModel):
    """RevokeWebhookEndpointInput

    :param endpoint_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type endpoint_id: str
    :param workspace_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type workspace_id: str
    """

    endpoint_id: str = Field(
        validation_alias="endpointId",
        serialization_alias="endpointId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    workspace_id: str = Field(
        validation_alias="workspaceId",
        serialization_alias="workspaceId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
