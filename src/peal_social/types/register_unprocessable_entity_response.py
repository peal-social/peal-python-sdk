from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .webhook_already_exists_encoded import WebhookAlreadyExistsEncoded
from .empty_webhook_events_encoded import EmptyWebhookEventsEncoded
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of RegisterUnprocessableEntityResponse
class RegisterUnprocessableEntityResponse_WebhookAlreadyExists(
    WebhookAlreadyExistsEncoded
):
    pass


# fernMode variant type for a shared-component member of RegisterUnprocessableEntityResponse
class RegisterUnprocessableEntityResponse_EmptyWebhookEvents(EmptyWebhookEventsEncoded):
    pass


# fernMode variant type for a shared-component member of RegisterUnprocessableEntityResponse
class RegisterUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of RegisterUnprocessableEntityResponse
class RegisterUnprocessableEntityResponse_CommandIdReused(CommandIdReusedEncoded):
    pass


# Union type for RegisterUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
RegisterUnprocessableEntityResponse = Union[
    WebhookAlreadyExistsEncoded,
    EmptyWebhookEventsEncoded,
    ConsistencyTimeoutEncodedData,
    CommandIdReusedEncoded,
]
# TypeAdapter for runtime validation of RegisterUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

RegisterUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    RegisterUnprocessableEntityResponse
)
