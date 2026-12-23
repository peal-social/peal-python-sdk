from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .api_key_already_exists_encoded import ApiKeyAlreadyExistsEncoded
from .empty_key_scopes_encoded import EmptyKeyScopesEncoded
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of IssueApiKeyUnprocessableEntityResponse
class IssueApiKeyUnprocessableEntityResponse_ApiKeyAlreadyExists(
    ApiKeyAlreadyExistsEncoded
):
    pass


# fernMode variant type for a shared-component member of IssueApiKeyUnprocessableEntityResponse
class IssueApiKeyUnprocessableEntityResponse_EmptyKeyScopes(EmptyKeyScopesEncoded):
    pass


# fernMode variant type for a shared-component member of IssueApiKeyUnprocessableEntityResponse
class IssueApiKeyUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of IssueApiKeyUnprocessableEntityResponse
class IssueApiKeyUnprocessableEntityResponse_CommandIdReused(CommandIdReusedEncoded):
    pass


# Union type for IssueApiKeyUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
IssueApiKeyUnprocessableEntityResponse = Union[
    ApiKeyAlreadyExistsEncoded,
    EmptyKeyScopesEncoded,
    ConsistencyTimeoutEncodedData,
    CommandIdReusedEncoded,
]
# TypeAdapter for runtime validation of IssueApiKeyUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

IssueApiKeyUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    IssueApiKeyUnprocessableEntityResponse
)
