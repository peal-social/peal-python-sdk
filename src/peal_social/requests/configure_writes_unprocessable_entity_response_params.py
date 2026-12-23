from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from .ad_account_not_found_encoded_params import AdAccountNotFoundEncodedParams
from .ad_account_disconnected_error_encoded_params import (
    AdAccountDisconnectedErrorEncodedParams,
)
from .ad_account_currency_unknown_encoded_params import (
    AdAccountCurrencyUnknownEncodedParams,
)
from .invalid_spend_ceiling_encoded_params import InvalidSpendCeilingEncodedParams
from .consistency_timeout_encoded_params import ConsistencyTimeoutEncodedParams
from .command_id_reused_encoded_params import CommandIdReusedEncodedParams


ConfigureWritesUnprocessableEntityResponseParams = Union[
    AdAccountNotFoundEncodedParams,
    AdAccountDisconnectedErrorEncodedParams,
    AdAccountCurrencyUnknownEncodedParams,
    InvalidSpendCeilingEncodedParams,
    ConsistencyTimeoutEncodedParams,
    CommandIdReusedEncodedParams,
]
