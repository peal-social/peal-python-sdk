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


# fernMode variant type for a shared-component member of UnprocessableEntityErrorBody
class UnprocessableEntityErrorBody_PostNotFound(PostNotFoundEncoded):
    pass


# fernMode variant type for a shared-component member of UnprocessableEntityErrorBody
class UnprocessableEntityErrorBody_PostNotEditable(PostNotEditableEncoded):
    pass


# fernMode variant type for a shared-component member of UnprocessableEntityErrorBody
class UnprocessableEntityErrorBody_EmptyPostParts(EmptyPostPartsEncoded):
    pass


# fernMode variant type for a shared-component member of UnprocessableEntityErrorBody
class UnprocessableEntityErrorBody_EmptyPostTargets(EmptyPostTargetsEncoded):
    pass


# fernMode variant type for a shared-component member of UnprocessableEntityErrorBody
class UnprocessableEntityErrorBody_ConsistencyTimeout(ConsistencyTimeoutEncodedData):
    pass


# fernMode variant type for a shared-component member of UnprocessableEntityErrorBody
class UnprocessableEntityErrorBody_CommandIdReused(CommandIdReusedEncoded):
    pass


# Union type for UnprocessableEntityErrorBody
# Pydantic will attempt to validate against each type in order
UnprocessableEntityErrorBody = Union[
    PostNotFoundEncoded,
    PostNotEditableEncoded,
    EmptyPostPartsEncoded,
    EmptyPostTargetsEncoded,
    ConsistencyTimeoutEncodedData,
    CommandIdReusedEncoded,
]
# TypeAdapter for runtime validation of UnprocessableEntityErrorBody
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

UnprocessableEntityErrorBody_adapter: TypeAdapter[Any] = TypeAdapter(
    UnprocessableEntityErrorBody
)
