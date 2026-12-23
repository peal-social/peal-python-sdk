from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .api_scope import ApiScope


class IssueApiKeyInput(BaseModel):
    """IssueApiKeyInput

    :param api_key_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type api_key_id: str
    :param digest: digest
    :type digest: str
    :param label: label
    :type label: str
    :param prefix: prefix
    :type prefix: str
    :param scopes: scopes
    :type scopes: List[ApiScope]
    :param workspace_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type workspace_id: str
    """

    api_key_id: str = Field(
        validation_alias="apiKeyId",
        serialization_alias="apiKeyId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    digest: str
    label: str
    prefix: str
    scopes: List[ApiScope]
    workspace_id: str = Field(
        validation_alias="workspaceId",
        serialization_alias="workspaceId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
