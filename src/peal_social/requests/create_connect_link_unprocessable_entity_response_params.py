from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from .connect_link_already_exists_encoded_params import (
    ConnectLinkAlreadyExistsEncodedParams,
)
from .consistency_timeout_encoded_params import ConsistencyTimeoutEncodedParams
from .command_id_reused_encoded_params import CommandIdReusedEncodedParams


CreateConnectLinkUnprocessableEntityResponseParams = Union[
    ConnectLinkAlreadyExistsEncodedParams,
    ConsistencyTimeoutEncodedParams,
    CommandIdReusedEncodedParams,
]
