from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of ConnectUnprocessableEntityResponse
class ConnectUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of ConnectUnprocessableEntityResponse
class ConnectUnprocessableEntityResponse_CommandIdReused(CommandIdReusedEncoded):
    pass


# Union type for ConnectUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
ConnectUnprocessableEntityResponse = Union[
    ConsistencyTimeoutEncodedData, CommandIdReusedEncoded
]
# TypeAdapter for runtime validation of ConnectUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ConnectUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    ConnectUnprocessableEntityResponse
)
