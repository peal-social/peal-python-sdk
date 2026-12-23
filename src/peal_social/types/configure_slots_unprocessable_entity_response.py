from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of ConfigureSlotsUnprocessableEntityResponse
class ConfigureSlotsUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of ConfigureSlotsUnprocessableEntityResponse
class ConfigureSlotsUnprocessableEntityResponse_CommandIdReused(CommandIdReusedEncoded):
    pass


# Union type for ConfigureSlotsUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
ConfigureSlotsUnprocessableEntityResponse = Union[
    ConsistencyTimeoutEncodedData, CommandIdReusedEncoded
]
# TypeAdapter for runtime validation of ConfigureSlotsUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ConfigureSlotsUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    ConfigureSlotsUnprocessableEntityResponse
)
