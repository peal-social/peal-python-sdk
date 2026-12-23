from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .proposal_not_found_encoded import ProposalNotFoundEncoded
from .proposal_not_pending_encoded import ProposalNotPendingEncoded
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of RejectChangeUnprocessableEntityResponse
class RejectChangeUnprocessableEntityResponse_ProposalNotFound(ProposalNotFoundEncoded):
    pass


# fernMode variant type for a shared-component member of RejectChangeUnprocessableEntityResponse
class RejectChangeUnprocessableEntityResponse_ProposalNotPending(
    ProposalNotPendingEncoded
):
    pass


# fernMode variant type for a shared-component member of RejectChangeUnprocessableEntityResponse
class RejectChangeUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of RejectChangeUnprocessableEntityResponse
class RejectChangeUnprocessableEntityResponse_CommandIdReused(CommandIdReusedEncoded):
    pass


# Union type for RejectChangeUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
RejectChangeUnprocessableEntityResponse = Union[
    ProposalNotFoundEncoded,
    ProposalNotPendingEncoded,
    ConsistencyTimeoutEncodedData,
    CommandIdReusedEncoded,
]
# TypeAdapter for runtime validation of RejectChangeUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

RejectChangeUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    RejectChangeUnprocessableEntityResponse
)
