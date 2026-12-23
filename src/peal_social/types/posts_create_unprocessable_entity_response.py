from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .post_already_exists_encoded import PostAlreadyExistsEncoded
from .empty_post_parts_encoded import EmptyPostPartsEncoded
from .empty_post_targets_encoded import EmptyPostTargetsEncoded
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of PostsCreateUnprocessableEntityResponse
class PostsCreateUnprocessableEntityResponse_PostAlreadyExists(
    PostAlreadyExistsEncoded
):
    pass


# fernMode variant type for a shared-component member of PostsCreateUnprocessableEntityResponse
class PostsCreateUnprocessableEntityResponse_EmptyPostParts(EmptyPostPartsEncoded):
    pass


# fernMode variant type for a shared-component member of PostsCreateUnprocessableEntityResponse
class PostsCreateUnprocessableEntityResponse_EmptyPostTargets(EmptyPostTargetsEncoded):
    pass


# fernMode variant type for a shared-component member of PostsCreateUnprocessableEntityResponse
class PostsCreateUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of PostsCreateUnprocessableEntityResponse
class PostsCreateUnprocessableEntityResponse_CommandIdReused(CommandIdReusedEncoded):
    pass


# Union type for PostsCreateUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
PostsCreateUnprocessableEntityResponse = Union[
    PostAlreadyExistsEncoded,
    EmptyPostPartsEncoded,
    EmptyPostTargetsEncoded,
    ConsistencyTimeoutEncodedData,
    CommandIdReusedEncoded,
]
# TypeAdapter for runtime validation of PostsCreateUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PostsCreateUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    PostsCreateUnprocessableEntityResponse
)
