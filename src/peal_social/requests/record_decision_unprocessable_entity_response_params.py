from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from .review_batch_not_found_encoded_params import ReviewBatchNotFoundEncodedParams
from .review_batch_closed_encoded_params import ReviewBatchClosedEncodedParams
from .review_batch_expired_encoded_params import ReviewBatchExpiredEncodedParams
from .invalid_review_token_encoded_params import InvalidReviewTokenEncodedParams
from .post_not_in_review_batch_encoded_params import PostNotInReviewBatchEncodedParams
from .consistency_timeout_encoded_params import ConsistencyTimeoutEncodedParams
from .command_id_reused_encoded_params import CommandIdReusedEncodedParams


RecordDecisionUnprocessableEntityResponseParams = Union[
    ReviewBatchNotFoundEncodedParams,
    ReviewBatchClosedEncodedParams,
    ReviewBatchExpiredEncodedParams,
    InvalidReviewTokenEncodedParams,
    PostNotInReviewBatchEncodedParams,
    ConsistencyTimeoutEncodedParams,
    CommandIdReusedEncodedParams,
]
