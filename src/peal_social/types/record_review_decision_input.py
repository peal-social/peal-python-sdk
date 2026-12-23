from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

RecordReviewDecisionInputDecision = typing.Union[
    typing.Literal["approved", "changesRequested"], typing.Any
]


class RecordReviewDecisionInput(BaseModel):
    """RecordReviewDecisionInput

    :param comment: comment
    :type comment: str
    :param decision: decision
    :type decision: RecordReviewDecisionInputDecision
    :param post_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type post_id: str
    :param review_batch_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type review_batch_id: str
    :param reviewer_name: reviewer_name
    :type reviewer_name: str
    :param token_digest: token_digest
    :type token_digest: str
    """

    comment: Optional[str]
    decision: RecordReviewDecisionInputDecision
    post_id: str = Field(
        validation_alias="postId",
        serialization_alias="postId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    review_batch_id: str = Field(
        validation_alias="reviewBatchId",
        serialization_alias="reviewBatchId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    reviewer_name: str = Field(
        validation_alias="reviewerName", serialization_alias="reviewerName"
    )
    token_digest: Optional[str] = Field(
        validation_alias="tokenDigest", serialization_alias="tokenDigest"
    )
