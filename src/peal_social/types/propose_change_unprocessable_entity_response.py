from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .proposal_already_exists_encoded import ProposalAlreadyExistsEncoded
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of ProposeChangeUnprocessableEntityResponse
class ProposeChangeUnprocessableEntityResponse_ProposalAlreadyExists(
    ProposalAlreadyExistsEncoded
):
    pass


# fernMode variant type for a shared-component member of ProposeChangeUnprocessableEntityResponse
class ProposeChangeUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of ProposeChangeUnprocessableEntityResponse
class ProposeChangeUnprocessableEntityResponse_CommandIdReused(CommandIdReusedEncoded):
    pass


# Union type for ProposeChangeUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
ProposeChangeUnprocessableEntityResponse = Union[
    ProposalAlreadyExistsEncoded, ConsistencyTimeoutEncodedData, CommandIdReusedEncoded
]
# TypeAdapter for runtime validation of ProposeChangeUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ProposeChangeUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    ProposeChangeUnprocessableEntityResponse
)
