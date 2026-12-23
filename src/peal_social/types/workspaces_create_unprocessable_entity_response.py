from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .workspace_already_exists_encoded import WorkspaceAlreadyExistsEncoded
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of WorkspacesCreateUnprocessableEntityResponse
class WorkspacesCreateUnprocessableEntityResponse_WorkspaceAlreadyExists(
    WorkspaceAlreadyExistsEncoded
):
    pass


# fernMode variant type for a shared-component member of WorkspacesCreateUnprocessableEntityResponse
class WorkspacesCreateUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of WorkspacesCreateUnprocessableEntityResponse
class WorkspacesCreateUnprocessableEntityResponse_CommandIdReused(
    CommandIdReusedEncoded
):
    pass


# Union type for WorkspacesCreateUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
WorkspacesCreateUnprocessableEntityResponse = Union[
    WorkspaceAlreadyExistsEncoded, ConsistencyTimeoutEncodedData, CommandIdReusedEncoded
]
# TypeAdapter for runtime validation of WorkspacesCreateUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

WorkspacesCreateUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    WorkspacesCreateUnprocessableEntityResponse
)
