from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .workspace_not_active_encoded import WorkspaceNotActiveEncoded
from .invitation_not_found_encoded import InvitationNotFoundEncoded
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of RevokeInvitationUnprocessableEntityResponse
class RevokeInvitationUnprocessableEntityResponse_WorkspaceNotActive(
    WorkspaceNotActiveEncoded
):
    pass


# fernMode variant type for a shared-component member of RevokeInvitationUnprocessableEntityResponse
class RevokeInvitationUnprocessableEntityResponse_InvitationNotFound(
    InvitationNotFoundEncoded
):
    pass


# fernMode variant type for a shared-component member of RevokeInvitationUnprocessableEntityResponse
class RevokeInvitationUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of RevokeInvitationUnprocessableEntityResponse
class RevokeInvitationUnprocessableEntityResponse_CommandIdReused(
    CommandIdReusedEncoded
):
    pass


# Union type for RevokeInvitationUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
RevokeInvitationUnprocessableEntityResponse = Union[
    WorkspaceNotActiveEncoded,
    InvitationNotFoundEncoded,
    ConsistencyTimeoutEncodedData,
    CommandIdReusedEncoded,
]
# TypeAdapter for runtime validation of RevokeInvitationUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

RevokeInvitationUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    RevokeInvitationUnprocessableEntityResponse
)
