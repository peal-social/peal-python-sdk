from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .review_batch_not_found_encoded import ReviewBatchNotFoundEncoded
from .review_batch_closed_encoded import ReviewBatchClosedEncoded
from .review_batch_expired_encoded import ReviewBatchExpiredEncoded
from .invalid_review_token_encoded import InvalidReviewTokenEncoded
from .post_not_in_review_batch_encoded import PostNotInReviewBatchEncoded
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of RecordDecisionUnprocessableEntityResponse
class RecordDecisionUnprocessableEntityResponse_ReviewBatchNotFound(
    ReviewBatchNotFoundEncoded
):
    pass


# fernMode variant type for a shared-component member of RecordDecisionUnprocessableEntityResponse
class RecordDecisionUnprocessableEntityResponse_ReviewBatchClosed(
    ReviewBatchClosedEncoded
):
    pass


# fernMode variant type for a shared-component member of RecordDecisionUnprocessableEntityResponse
class RecordDecisionUnprocessableEntityResponse_ReviewBatchExpired(
    ReviewBatchExpiredEncoded
):
    pass


# fernMode variant type for a shared-component member of RecordDecisionUnprocessableEntityResponse
class RecordDecisionUnprocessableEntityResponse_InvalidReviewToken(
    InvalidReviewTokenEncoded
):
    pass


# fernMode variant type for a shared-component member of RecordDecisionUnprocessableEntityResponse
class RecordDecisionUnprocessableEntityResponse_PostNotInReviewBatch(
    PostNotInReviewBatchEncoded
):
    pass


# fernMode variant type for a shared-component member of RecordDecisionUnprocessableEntityResponse
class RecordDecisionUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of RecordDecisionUnprocessableEntityResponse
class RecordDecisionUnprocessableEntityResponse_CommandIdReused(CommandIdReusedEncoded):
    pass


# Union type for RecordDecisionUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
RecordDecisionUnprocessableEntityResponse = Union[
    ReviewBatchNotFoundEncoded,
    ReviewBatchClosedEncoded,
    ReviewBatchExpiredEncoded,
    InvalidReviewTokenEncoded,
    PostNotInReviewBatchEncoded,
    ConsistencyTimeoutEncodedData,
    CommandIdReusedEncoded,
]
# TypeAdapter for runtime validation of RecordDecisionUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

RecordDecisionUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    RecordDecisionUnprocessableEntityResponse
)
