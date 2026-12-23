from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from .workspace_not_active_encoded_params import WorkspaceNotActiveEncodedParams
from .invitation_not_found_encoded_params import InvitationNotFoundEncodedParams
from .member_already_exists_encoded_params import MemberAlreadyExistsEncodedParams
from .consistency_timeout_encoded_params import ConsistencyTimeoutEncodedParams
from .command_id_reused_encoded_params import CommandIdReusedEncodedParams


AcceptInvitationUnprocessableEntityResponseParams = Union[
    WorkspaceNotActiveEncodedParams,
    InvitationNotFoundEncodedParams,
    MemberAlreadyExistsEncodedParams,
    ConsistencyTimeoutEncodedParams,
    CommandIdReusedEncodedParams,
]
