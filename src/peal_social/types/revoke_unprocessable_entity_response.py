from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .webhook_not_found_encoded import WebhookNotFoundEncoded
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of RevokeUnprocessableEntityResponse
class RevokeUnprocessableEntityResponse_WebhookNotFound(WebhookNotFoundEncoded):
    pass


# fernMode variant type for a shared-component member of RevokeUnprocessableEntityResponse
class RevokeUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of RevokeUnprocessableEntityResponse
class RevokeUnprocessableEntityResponse_CommandIdReused(CommandIdReusedEncoded):
    pass


# Union type for RevokeUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
RevokeUnprocessableEntityResponse = Union[
    WebhookNotFoundEncoded, ConsistencyTimeoutEncodedData, CommandIdReusedEncoded
]
# TypeAdapter for runtime validation of RevokeUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

RevokeUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    RevokeUnprocessableEntityResponse
)
