from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .billing_not_active_encoded import BillingNotActiveEncoded
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of CancelSubscriptionUnprocessableEntityResponse
class CancelSubscriptionUnprocessableEntityResponse_BillingNotActive(
    BillingNotActiveEncoded
):
    pass


# fernMode variant type for a shared-component member of CancelSubscriptionUnprocessableEntityResponse
class CancelSubscriptionUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of CancelSubscriptionUnprocessableEntityResponse
class CancelSubscriptionUnprocessableEntityResponse_CommandIdReused(
    CommandIdReusedEncoded
):
    pass


# Union type for CancelSubscriptionUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
CancelSubscriptionUnprocessableEntityResponse = Union[
    BillingNotActiveEncoded, ConsistencyTimeoutEncodedData, CommandIdReusedEncoded
]
# TypeAdapter for runtime validation of CancelSubscriptionUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

CancelSubscriptionUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    CancelSubscriptionUnprocessableEntityResponse
)
