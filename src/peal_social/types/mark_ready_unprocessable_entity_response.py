from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .media_not_found_encoded import MediaNotFoundEncoded
from .media_already_deleted_encoded import MediaAlreadyDeletedEncoded
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of MarkReadyUnprocessableEntityResponse
class MarkReadyUnprocessableEntityResponse_MediaNotFound(MediaNotFoundEncoded):
    pass


# fernMode variant type for a shared-component member of MarkReadyUnprocessableEntityResponse
class MarkReadyUnprocessableEntityResponse_MediaAlreadyDeleted(
    MediaAlreadyDeletedEncoded
):
    pass


# fernMode variant type for a shared-component member of MarkReadyUnprocessableEntityResponse
class MarkReadyUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of MarkReadyUnprocessableEntityResponse
class MarkReadyUnprocessableEntityResponse_CommandIdReused(CommandIdReusedEncoded):
    pass


# Union type for MarkReadyUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
MarkReadyUnprocessableEntityResponse = Union[
    MediaNotFoundEncoded,
    MediaAlreadyDeletedEncoded,
    ConsistencyTimeoutEncodedData,
    CommandIdReusedEncoded,
]
# TypeAdapter for runtime validation of MarkReadyUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

MarkReadyUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    MarkReadyUnprocessableEntityResponse
)
