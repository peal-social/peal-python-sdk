from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .media_already_exists_encoded import MediaAlreadyExistsEncoded
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of ReserveUploadUnprocessableEntityResponse
class ReserveUploadUnprocessableEntityResponse_MediaAlreadyExists(
    MediaAlreadyExistsEncoded
):
    pass


# fernMode variant type for a shared-component member of ReserveUploadUnprocessableEntityResponse
class ReserveUploadUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of ReserveUploadUnprocessableEntityResponse
class ReserveUploadUnprocessableEntityResponse_CommandIdReused(CommandIdReusedEncoded):
    pass


# Union type for ReserveUploadUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
ReserveUploadUnprocessableEntityResponse = Union[
    MediaAlreadyExistsEncoded, ConsistencyTimeoutEncodedData, CommandIdReusedEncoded
]
# TypeAdapter for runtime validation of ReserveUploadUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ReserveUploadUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    ReserveUploadUnprocessableEntityResponse
)
