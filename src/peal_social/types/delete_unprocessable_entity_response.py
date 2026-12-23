from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .media_not_found_encoded import MediaNotFoundEncoded
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of DeleteUnprocessableEntityResponse
class DeleteUnprocessableEntityResponse_MediaNotFound(MediaNotFoundEncoded):
    pass


# fernMode variant type for a shared-component member of DeleteUnprocessableEntityResponse
class DeleteUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of DeleteUnprocessableEntityResponse
class DeleteUnprocessableEntityResponse_CommandIdReused(CommandIdReusedEncoded):
    pass


# Union type for DeleteUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
DeleteUnprocessableEntityResponse = Union[
    MediaNotFoundEncoded, ConsistencyTimeoutEncodedData, CommandIdReusedEncoded
]
# TypeAdapter for runtime validation of DeleteUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DeleteUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    DeleteUnprocessableEntityResponse
)
