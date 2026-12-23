from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class RevokeApiKeyInput(BaseModel):
    """RevokeApiKeyInput

    :param api_key_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type api_key_id: str
    :param workspace_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type workspace_id: str
    """

    api_key_id: str = Field(
        validation_alias="apiKeyId",
        serialization_alias="apiKeyId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    workspace_id: str = Field(
        validation_alias="workspaceId",
        serialization_alias="workspaceId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
