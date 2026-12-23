from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .ad_account_not_found_encoded import AdAccountNotFoundEncoded
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of DisconnectAccountUnprocessableEntityResponse
class DisconnectAccountUnprocessableEntityResponse_AdAccountNotFound(
    AdAccountNotFoundEncoded
):
    pass


# fernMode variant type for a shared-component member of DisconnectAccountUnprocessableEntityResponse
class DisconnectAccountUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of DisconnectAccountUnprocessableEntityResponse
class DisconnectAccountUnprocessableEntityResponse_CommandIdReused(
    CommandIdReusedEncoded
):
    pass


# Union type for DisconnectAccountUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
DisconnectAccountUnprocessableEntityResponse = Union[
    AdAccountNotFoundEncoded, ConsistencyTimeoutEncodedData, CommandIdReusedEncoded
]
# TypeAdapter for runtime validation of DisconnectAccountUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DisconnectAccountUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    DisconnectAccountUnprocessableEntityResponse
)
