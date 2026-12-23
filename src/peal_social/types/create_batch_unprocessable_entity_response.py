from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .review_batch_already_exists_encoded import ReviewBatchAlreadyExistsEncoded
from .review_batch_empty_encoded import ReviewBatchEmptyEncoded
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of CreateBatchUnprocessableEntityResponse
class CreateBatchUnprocessableEntityResponse_ReviewBatchAlreadyExists(
    ReviewBatchAlreadyExistsEncoded
):
    pass


# fernMode variant type for a shared-component member of CreateBatchUnprocessableEntityResponse
class CreateBatchUnprocessableEntityResponse_ReviewBatchEmpty(ReviewBatchEmptyEncoded):
    pass


# fernMode variant type for a shared-component member of CreateBatchUnprocessableEntityResponse
class CreateBatchUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of CreateBatchUnprocessableEntityResponse
class CreateBatchUnprocessableEntityResponse_CommandIdReused(CommandIdReusedEncoded):
    pass


# Union type for CreateBatchUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
CreateBatchUnprocessableEntityResponse = Union[
    ReviewBatchAlreadyExistsEncoded,
    ReviewBatchEmptyEncoded,
    ConsistencyTimeoutEncodedData,
    CommandIdReusedEncoded,
]
# TypeAdapter for runtime validation of CreateBatchUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

CreateBatchUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    CreateBatchUnprocessableEntityResponse
)
