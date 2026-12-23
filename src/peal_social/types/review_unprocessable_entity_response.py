from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .post_not_found_encoded import PostNotFoundEncoded
from .post_not_editable_encoded import PostNotEditableEncoded
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of ReviewUnprocessableEntityResponse
class ReviewUnprocessableEntityResponse_PostNotFound(PostNotFoundEncoded):
    pass


# fernMode variant type for a shared-component member of ReviewUnprocessableEntityResponse
class ReviewUnprocessableEntityResponse_PostNotEditable(PostNotEditableEncoded):
    pass


# fernMode variant type for a shared-component member of ReviewUnprocessableEntityResponse
class ReviewUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of ReviewUnprocessableEntityResponse
class ReviewUnprocessableEntityResponse_CommandIdReused(CommandIdReusedEncoded):
    pass


# Union type for ReviewUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
ReviewUnprocessableEntityResponse = Union[
    PostNotFoundEncoded,
    PostNotEditableEncoded,
    ConsistencyTimeoutEncodedData,
    CommandIdReusedEncoded,
]
# TypeAdapter for runtime validation of ReviewUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ReviewUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    ReviewUnprocessableEntityResponse
)
