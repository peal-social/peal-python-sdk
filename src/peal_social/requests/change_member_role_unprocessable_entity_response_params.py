from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from .workspace_not_active_encoded_params import WorkspaceNotActiveEncodedParams
from .member_not_found_encoded_params import MemberNotFoundEncodedParams
from .last_owner_required_encoded_params import LastOwnerRequiredEncodedParams
from .consistency_timeout_encoded_params import ConsistencyTimeoutEncodedParams
from .command_id_reused_encoded_params import CommandIdReusedEncodedParams


ChangeMemberRoleUnprocessableEntityResponseParams = Union[
    WorkspaceNotActiveEncodedParams,
    MemberNotFoundEncodedParams,
    LastOwnerRequiredEncodedParams,
    ConsistencyTimeoutEncodedParams,
    CommandIdReusedEncodedParams,
]
