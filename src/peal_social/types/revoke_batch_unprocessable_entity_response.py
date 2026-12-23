from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .review_batch_not_found_encoded import ReviewBatchNotFoundEncoded
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of RevokeBatchUnprocessableEntityResponse
class RevokeBatchUnprocessableEntityResponse_ReviewBatchNotFound(
    ReviewBatchNotFoundEncoded
):
    pass


# fernMode variant type for a shared-component member of RevokeBatchUnprocessableEntityResponse
class RevokeBatchUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of RevokeBatchUnprocessableEntityResponse
class RevokeBatchUnprocessableEntityResponse_CommandIdReused(CommandIdReusedEncoded):
    pass


# Union type for RevokeBatchUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
RevokeBatchUnprocessableEntityResponse = Union[
    ReviewBatchNotFoundEncoded, ConsistencyTimeoutEncodedData, CommandIdReusedEncoded
]
# TypeAdapter for runtime validation of RevokeBatchUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

RevokeBatchUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    RevokeBatchUnprocessableEntityResponse
)
