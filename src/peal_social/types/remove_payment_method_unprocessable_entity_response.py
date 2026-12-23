from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .billing_not_active_encoded import BillingNotActiveEncoded
from .active_subscription_blocks_card_removal_encoded import (
    ActiveSubscriptionBlocksCardRemovalEncoded,
)
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of RemovePaymentMethodUnprocessableEntityResponse
class RemovePaymentMethodUnprocessableEntityResponse_BillingNotActive(
    BillingNotActiveEncoded
):
    pass


# fernMode variant type for a shared-component member of RemovePaymentMethodUnprocessableEntityResponse
class RemovePaymentMethodUnprocessableEntityResponse_ActiveSubscriptionBlocksCardRemoval(
    ActiveSubscriptionBlocksCardRemovalEncoded
):
    pass


# fernMode variant type for a shared-component member of RemovePaymentMethodUnprocessableEntityResponse
class RemovePaymentMethodUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of RemovePaymentMethodUnprocessableEntityResponse
class RemovePaymentMethodUnprocessableEntityResponse_CommandIdReused(
    CommandIdReusedEncoded
):
    pass


# Union type for RemovePaymentMethodUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
RemovePaymentMethodUnprocessableEntityResponse = Union[
    BillingNotActiveEncoded,
    ActiveSubscriptionBlocksCardRemovalEncoded,
    ConsistencyTimeoutEncodedData,
    CommandIdReusedEncoded,
]
# TypeAdapter for runtime validation of RemovePaymentMethodUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

RemovePaymentMethodUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    RemovePaymentMethodUnprocessableEntityResponse
)
