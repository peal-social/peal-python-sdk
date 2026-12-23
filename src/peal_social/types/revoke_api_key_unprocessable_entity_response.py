from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .api_key_not_found_encoded import ApiKeyNotFoundEncoded
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of RevokeApiKeyUnprocessableEntityResponse
class RevokeApiKeyUnprocessableEntityResponse_ApiKeyNotFound(ApiKeyNotFoundEncoded):
    pass


# fernMode variant type for a shared-component member of RevokeApiKeyUnprocessableEntityResponse
class RevokeApiKeyUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of RevokeApiKeyUnprocessableEntityResponse
class RevokeApiKeyUnprocessableEntityResponse_CommandIdReused(CommandIdReusedEncoded):
    pass


# Union type for RevokeApiKeyUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
RevokeApiKeyUnprocessableEntityResponse = Union[
    ApiKeyNotFoundEncoded, ConsistencyTimeoutEncodedData, CommandIdReusedEncoded
]
# TypeAdapter for runtime validation of RevokeApiKeyUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

RevokeApiKeyUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    RevokeApiKeyUnprocessableEntityResponse
)
