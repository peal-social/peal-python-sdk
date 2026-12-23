from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .workspace_not_active_encoded import WorkspaceNotActiveEncoded
from .member_not_found_encoded import MemberNotFoundEncoded
from .last_owner_required_encoded import LastOwnerRequiredEncoded
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of ChangeMemberRoleUnprocessableEntityResponse
class ChangeMemberRoleUnprocessableEntityResponse_WorkspaceNotActive(
    WorkspaceNotActiveEncoded
):
    pass


# fernMode variant type for a shared-component member of ChangeMemberRoleUnprocessableEntityResponse
class ChangeMemberRoleUnprocessableEntityResponse_MemberNotFound(MemberNotFoundEncoded):
    pass


# fernMode variant type for a shared-component member of ChangeMemberRoleUnprocessableEntityResponse
class ChangeMemberRoleUnprocessableEntityResponse_LastOwnerRequired(
    LastOwnerRequiredEncoded
):
    pass


# fernMode variant type for a shared-component member of ChangeMemberRoleUnprocessableEntityResponse
class ChangeMemberRoleUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of ChangeMemberRoleUnprocessableEntityResponse
class ChangeMemberRoleUnprocessableEntityResponse_CommandIdReused(
    CommandIdReusedEncoded
):
    pass


# Union type for ChangeMemberRoleUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
ChangeMemberRoleUnprocessableEntityResponse = Union[
    WorkspaceNotActiveEncoded,
    MemberNotFoundEncoded,
    LastOwnerRequiredEncoded,
    ConsistencyTimeoutEncodedData,
    CommandIdReusedEncoded,
]
# TypeAdapter for runtime validation of ChangeMemberRoleUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ChangeMemberRoleUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    ChangeMemberRoleUnprocessableEntityResponse
)
