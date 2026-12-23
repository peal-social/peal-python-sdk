from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .workspace_not_active_encoded import WorkspaceNotActiveEncoded
from .invitation_not_found_encoded import InvitationNotFoundEncoded
from .member_already_exists_encoded import MemberAlreadyExistsEncoded
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of AcceptInvitationUnprocessableEntityResponse
class AcceptInvitationUnprocessableEntityResponse_WorkspaceNotActive(
    WorkspaceNotActiveEncoded
):
    pass


# fernMode variant type for a shared-component member of AcceptInvitationUnprocessableEntityResponse
class AcceptInvitationUnprocessableEntityResponse_InvitationNotFound(
    InvitationNotFoundEncoded
):
    pass


# fernMode variant type for a shared-component member of AcceptInvitationUnprocessableEntityResponse
class AcceptInvitationUnprocessableEntityResponse_MemberAlreadyExists(
    MemberAlreadyExistsEncoded
):
    pass


# fernMode variant type for a shared-component member of AcceptInvitationUnprocessableEntityResponse
class AcceptInvitationUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of AcceptInvitationUnprocessableEntityResponse
class AcceptInvitationUnprocessableEntityResponse_CommandIdReused(
    CommandIdReusedEncoded
):
    pass


# Union type for AcceptInvitationUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
AcceptInvitationUnprocessableEntityResponse = Union[
    WorkspaceNotActiveEncoded,
    InvitationNotFoundEncoded,
    MemberAlreadyExistsEncoded,
    ConsistencyTimeoutEncodedData,
    CommandIdReusedEncoded,
]
# TypeAdapter for runtime validation of AcceptInvitationUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

AcceptInvitationUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    AcceptInvitationUnprocessableEntityResponse
)
