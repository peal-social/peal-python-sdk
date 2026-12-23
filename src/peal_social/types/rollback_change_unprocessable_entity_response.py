from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .proposal_not_found_encoded import ProposalNotFoundEncoded
from .proposal_not_verified_encoded import ProposalNotVerifiedEncoded
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of RollbackChangeUnprocessableEntityResponse
class RollbackChangeUnprocessableEntityResponse_ProposalNotFound(
    ProposalNotFoundEncoded
):
    pass


# fernMode variant type for a shared-component member of RollbackChangeUnprocessableEntityResponse
class RollbackChangeUnprocessableEntityResponse_ProposalNotVerified(
    ProposalNotVerifiedEncoded
):
    pass


# fernMode variant type for a shared-component member of RollbackChangeUnprocessableEntityResponse
class RollbackChangeUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of RollbackChangeUnprocessableEntityResponse
class RollbackChangeUnprocessableEntityResponse_CommandIdReused(CommandIdReusedEncoded):
    pass


# Union type for RollbackChangeUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
RollbackChangeUnprocessableEntityResponse = Union[
    ProposalNotFoundEncoded,
    ProposalNotVerifiedEncoded,
    ConsistencyTimeoutEncodedData,
    CommandIdReusedEncoded,
]
# TypeAdapter for runtime validation of RollbackChangeUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

RollbackChangeUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    RollbackChangeUnprocessableEntityResponse
)
