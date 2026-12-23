from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from .proposal_already_exists_encoded_params import ProposalAlreadyExistsEncodedParams
from .consistency_timeout_encoded_params import ConsistencyTimeoutEncodedParams
from .command_id_reused_encoded_params import CommandIdReusedEncodedParams


ProposeChangeUnprocessableEntityResponseParams = Union[
    ProposalAlreadyExistsEncodedParams,
    ConsistencyTimeoutEncodedParams,
    CommandIdReusedEncodedParams,
]
