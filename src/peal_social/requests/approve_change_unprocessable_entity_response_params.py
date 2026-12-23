from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from .ad_account_not_found_encoded_params import AdAccountNotFoundEncodedParams
from .proposal_not_found_encoded_params import ProposalNotFoundEncodedParams
from .proposal_not_pending_encoded_params import ProposalNotPendingEncodedParams
from .ad_account_not_approved_for_writes_encoded_params import (
    AdAccountNotApprovedForWritesEncodedParams,
)
from .ad_account_currency_unknown_encoded_params import (
    AdAccountCurrencyUnknownEncodedParams,
)
from .ad_spend_ceiling_exceeded_encoded_params import (
    AdSpendCeilingExceededEncodedParams,
)
from .consistency_timeout_encoded_params import ConsistencyTimeoutEncodedParams
from .command_id_reused_encoded_params import CommandIdReusedEncodedParams


ApproveChangeUnprocessableEntityResponseParams = Union[
    AdAccountNotFoundEncodedParams,
    ProposalNotFoundEncodedParams,
    ProposalNotPendingEncodedParams,
    AdAccountNotApprovedForWritesEncodedParams,
    AdAccountCurrencyUnknownEncodedParams,
    AdSpendCeilingExceededEncodedParams,
    ConsistencyTimeoutEncodedParams,
    CommandIdReusedEncodedParams,
]
