from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class CreateReviewBatchInput(BaseModel):
    """CreateReviewBatchInput

    :param expires_at: expires_at
    :type expires_at: str
    :param post_ids: post_ids
    :type post_ids: List[str]
    :param review_batch_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type review_batch_id: str
    :param title: title
    :type title: str
    :param token_digest: token_digest
    :type token_digest: str
    :param workspace_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type workspace_id: str
    """

    expires_at: str = Field(
        validation_alias="expiresAt", serialization_alias="expiresAt"
    )
    post_ids: List[str] = Field(
        validation_alias="postIds", serialization_alias="postIds"
    )
    review_batch_id: str = Field(
        validation_alias="reviewBatchId",
        serialization_alias="reviewBatchId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    title: str
    token_digest: str = Field(
        validation_alias="tokenDigest", serialization_alias="tokenDigest"
    )
    workspace_id: str = Field(
        validation_alias="workspaceId",
        serialization_alias="workspaceId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
