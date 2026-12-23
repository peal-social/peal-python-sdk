from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from .connection_not_found_encoded_params import ConnectionNotFoundEncodedParams
from .connection_disconnected_encoded_params import ConnectionDisconnectedEncodedParams
from .x_platform_only_encoded_params import XPlatformOnlyEncodedParams
from .consistency_timeout_encoded_params import ConsistencyTimeoutEncodedParams
from .command_id_reused_encoded_params import CommandIdReusedEncodedParams


SetXAnalyticsOptInUnprocessableEntityResponseParams = Union[
    ConnectionNotFoundEncodedParams,
    ConnectionDisconnectedEncodedParams,
    XPlatformOnlyEncodedParams,
    ConsistencyTimeoutEncodedParams,
    CommandIdReusedEncodedParams,
]
