from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .workspace_not_active_encoded import WorkspaceNotActiveEncoded
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of EraseUnprocessableEntityResponse
class EraseUnprocessableEntityResponse_WorkspaceNotActive(WorkspaceNotActiveEncoded):
    pass


# fernMode variant type for a shared-component member of EraseUnprocessableEntityResponse
class EraseUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of EraseUnprocessableEntityResponse
class EraseUnprocessableEntityResponse_CommandIdReused(CommandIdReusedEncoded):
    pass


# Union type for EraseUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
EraseUnprocessableEntityResponse = Union[
    WorkspaceNotActiveEncoded, ConsistencyTimeoutEncodedData, CommandIdReusedEncoded
]
# TypeAdapter for runtime validation of EraseUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

EraseUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    EraseUnprocessableEntityResponse
)
