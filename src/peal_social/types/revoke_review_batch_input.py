from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class RevokeReviewBatchInput(BaseModel):
    """RevokeReviewBatchInput

    :param review_batch_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type review_batch_id: str
    :param workspace_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type workspace_id: str
    """

    review_batch_id: str = Field(
        validation_alias="reviewBatchId",
        serialization_alias="reviewBatchId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    workspace_id: str = Field(
        validation_alias="workspaceId",
        serialization_alias="workspaceId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
