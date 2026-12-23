from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .post_not_found_encoded import PostNotFoundEncoded
from .post_not_editable_encoded import PostNotEditableEncoded
from .empty_post_parts_encoded import EmptyPostPartsEncoded
from .empty_post_targets_encoded import EmptyPostTargetsEncoded
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of UpdateUnprocessableEntityResponse
class UpdateUnprocessableEntityResponse_PostNotFound(PostNotFoundEncoded):
    pass


# fernMode variant type for a shared-component member of UpdateUnprocessableEntityResponse
class UpdateUnprocessableEntityResponse_PostNotEditable(PostNotEditableEncoded):
    pass


# fernMode variant type for a shared-component member of UpdateUnprocessableEntityResponse
class UpdateUnprocessableEntityResponse_EmptyPostParts(EmptyPostPartsEncoded):
    pass


# fernMode variant type for a shared-component member of UpdateUnprocessableEntityResponse
class UpdateUnprocessableEntityResponse_EmptyPostTargets(EmptyPostTargetsEncoded):
    pass


# fernMode variant type for a shared-component member of UpdateUnprocessableEntityResponse
class UpdateUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of UpdateUnprocessableEntityResponse
class UpdateUnprocessableEntityResponse_CommandIdReused(CommandIdReusedEncoded):
    pass


# Union type for UpdateUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
UpdateUnprocessableEntityResponse = Union[
    PostNotFoundEncoded,
    PostNotEditableEncoded,
    EmptyPostPartsEncoded,
    EmptyPostTargetsEncoded,
    ConsistencyTimeoutEncodedData,
    CommandIdReusedEncoded,
]
# TypeAdapter for runtime validation of UpdateUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

UpdateUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    UpdateUnprocessableEntityResponse
)
