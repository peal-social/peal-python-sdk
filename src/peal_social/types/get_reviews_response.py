from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel

GetReviewsResponseBatchesValueStatus = typing.Union[
    typing.Literal["open", "completed", "revoked"], typing.Any
]


class GetReviewsResponseBatchesValue(BaseModel):
    """GetReviewsResponseBatchesValue

    :param decided_count: decided_count
    :type decided_count: int
    :param expires_at: expires_at
    :type expires_at: str
    :param post_count: post_count
    :type post_count: int
    :param status: status
    :type status: GetReviewsResponseBatchesValueStatus
    :param title: title
    :type title: str
    """

    decided_count: int = Field(
        validation_alias="decidedCount", serialization_alias="decidedCount"
    )
    expires_at: str = Field(
        validation_alias="expiresAt", serialization_alias="expiresAt"
    )
    post_count: int = Field(
        validation_alias="postCount", serialization_alias="postCount"
    )
    status: GetReviewsResponseBatchesValueStatus
    title: str


class GetReviewsResponse(BaseModel):
    """GetReviewsResponse

    :param batches: batches
    :type batches: Dict[str, GetReviewsResponseBatchesValue]
    """

    batches: Dict[str, GetReviewsResponseBatchesValue]
