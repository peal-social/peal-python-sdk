from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from .billing_not_active_encoded_params import BillingNotActiveEncodedParams
from .active_subscription_blocks_card_removal_encoded_params import (
    ActiveSubscriptionBlocksCardRemovalEncodedParams,
)
from .consistency_timeout_encoded_params import ConsistencyTimeoutEncodedParams
from .command_id_reused_encoded_params import CommandIdReusedEncodedParams


RemovePaymentMethodUnprocessableEntityResponseParams = Union[
    BillingNotActiveEncodedParams,
    ActiveSubscriptionBlocksCardRemovalEncodedParams,
    ConsistencyTimeoutEncodedParams,
    CommandIdReusedEncodedParams,
]
