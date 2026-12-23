from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .post_not_found_encoded import PostNotFoundEncoded
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of CancelUnprocessableEntityResponse
class CancelUnprocessableEntityResponse_PostNotFound(PostNotFoundEncoded):
    pass


# fernMode variant type for a shared-component member of CancelUnprocessableEntityResponse
class CancelUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of CancelUnprocessableEntityResponse
class CancelUnprocessableEntityResponse_CommandIdReused(CommandIdReusedEncoded):
    pass


# Union type for CancelUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
CancelUnprocessableEntityResponse = Union[
    PostNotFoundEncoded, ConsistencyTimeoutEncodedData, CommandIdReusedEncoded
]
# TypeAdapter for runtime validation of CancelUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

CancelUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    CancelUnprocessableEntityResponse
)
