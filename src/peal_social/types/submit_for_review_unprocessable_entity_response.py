from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .post_not_found_encoded import PostNotFoundEncoded
from .post_not_editable_encoded import PostNotEditableEncoded
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of SubmitForReviewUnprocessableEntityResponse
class SubmitForReviewUnprocessableEntityResponse_PostNotFound(PostNotFoundEncoded):
    pass


# fernMode variant type for a shared-component member of SubmitForReviewUnprocessableEntityResponse
class SubmitForReviewUnprocessableEntityResponse_PostNotEditable(
    PostNotEditableEncoded
):
    pass


# fernMode variant type for a shared-component member of SubmitForReviewUnprocessableEntityResponse
class SubmitForReviewUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of SubmitForReviewUnprocessableEntityResponse
class SubmitForReviewUnprocessableEntityResponse_CommandIdReused(
    CommandIdReusedEncoded
):
    pass


# Union type for SubmitForReviewUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
SubmitForReviewUnprocessableEntityResponse = Union[
    PostNotFoundEncoded,
    PostNotEditableEncoded,
    ConsistencyTimeoutEncodedData,
    CommandIdReusedEncoded,
]
# TypeAdapter for runtime validation of SubmitForReviewUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

SubmitForReviewUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    SubmitForReviewUnprocessableEntityResponse
)
