from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .billing_not_active_encoded import BillingNotActiveEncoded
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of ConfigureXGuardrailUnprocessableEntityResponse
class ConfigureXGuardrailUnprocessableEntityResponse_BillingNotActive(
    BillingNotActiveEncoded
):
    pass


# fernMode variant type for a shared-component member of ConfigureXGuardrailUnprocessableEntityResponse
class ConfigureXGuardrailUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of ConfigureXGuardrailUnprocessableEntityResponse
class ConfigureXGuardrailUnprocessableEntityResponse_CommandIdReused(
    CommandIdReusedEncoded
):
    pass


# Union type for ConfigureXGuardrailUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
ConfigureXGuardrailUnprocessableEntityResponse = Union[
    BillingNotActiveEncoded, ConsistencyTimeoutEncodedData, CommandIdReusedEncoded
]
# TypeAdapter for runtime validation of ConfigureXGuardrailUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ConfigureXGuardrailUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    ConfigureXGuardrailUnprocessableEntityResponse
)
