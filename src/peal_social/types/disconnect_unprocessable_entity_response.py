from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .connection_not_found_encoded import ConnectionNotFoundEncoded
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of DisconnectUnprocessableEntityResponse
class DisconnectUnprocessableEntityResponse_ConnectionNotFound(
    ConnectionNotFoundEncoded
):
    pass


# fernMode variant type for a shared-component member of DisconnectUnprocessableEntityResponse
class DisconnectUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of DisconnectUnprocessableEntityResponse
class DisconnectUnprocessableEntityResponse_CommandIdReused(CommandIdReusedEncoded):
    pass


# Union type for DisconnectUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
DisconnectUnprocessableEntityResponse = Union[
    ConnectionNotFoundEncoded, ConsistencyTimeoutEncodedData, CommandIdReusedEncoded
]
# TypeAdapter for runtime validation of DisconnectUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DisconnectUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    DisconnectUnprocessableEntityResponse
)
