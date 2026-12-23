from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .ad_account_not_found_encoded import AdAccountNotFoundEncoded
from .ad_account_disconnected_error_encoded import AdAccountDisconnectedErrorEncoded
from .ad_account_currency_unknown_encoded import AdAccountCurrencyUnknownEncoded
from .invalid_spend_ceiling_encoded import InvalidSpendCeilingEncoded
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of ConfigureWritesUnprocessableEntityResponse
class ConfigureWritesUnprocessableEntityResponse_AdAccountNotFound(
    AdAccountNotFoundEncoded
):
    pass


# fernMode variant type for a shared-component member of ConfigureWritesUnprocessableEntityResponse
class ConfigureWritesUnprocessableEntityResponse_AdAccountDisconnectedError(
    AdAccountDisconnectedErrorEncoded
):
    pass


# fernMode variant type for a shared-component member of ConfigureWritesUnprocessableEntityResponse
class ConfigureWritesUnprocessableEntityResponse_AdAccountCurrencyUnknown(
    AdAccountCurrencyUnknownEncoded
):
    pass


# fernMode variant type for a shared-component member of ConfigureWritesUnprocessableEntityResponse
class ConfigureWritesUnprocessableEntityResponse_InvalidSpendCeiling(
    InvalidSpendCeilingEncoded
):
    pass


# fernMode variant type for a shared-component member of ConfigureWritesUnprocessableEntityResponse
class ConfigureWritesUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of ConfigureWritesUnprocessableEntityResponse
class ConfigureWritesUnprocessableEntityResponse_CommandIdReused(
    CommandIdReusedEncoded
):
    pass


# Union type for ConfigureWritesUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
ConfigureWritesUnprocessableEntityResponse = Union[
    AdAccountNotFoundEncoded,
    AdAccountDisconnectedErrorEncoded,
    AdAccountCurrencyUnknownEncoded,
    InvalidSpendCeilingEncoded,
    ConsistencyTimeoutEncodedData,
    CommandIdReusedEncoded,
]
# TypeAdapter for runtime validation of ConfigureWritesUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ConfigureWritesUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    ConfigureWritesUnprocessableEntityResponse
)
