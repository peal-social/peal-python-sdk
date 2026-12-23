from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .connection_not_found_encoded import ConnectionNotFoundEncoded
from .connection_disconnected_encoded import ConnectionDisconnectedEncoded
from .x_platform_only_encoded import XPlatformOnlyEncoded
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of SetXAnalyticsOptInUnprocessableEntityResponse
class SetXAnalyticsOptInUnprocessableEntityResponse_ConnectionNotFound(
    ConnectionNotFoundEncoded
):
    pass


# fernMode variant type for a shared-component member of SetXAnalyticsOptInUnprocessableEntityResponse
class SetXAnalyticsOptInUnprocessableEntityResponse_ConnectionDisconnected(
    ConnectionDisconnectedEncoded
):
    pass


# fernMode variant type for a shared-component member of SetXAnalyticsOptInUnprocessableEntityResponse
class SetXAnalyticsOptInUnprocessableEntityResponse_XPlatformOnly(XPlatformOnlyEncoded):
    pass


# fernMode variant type for a shared-component member of SetXAnalyticsOptInUnprocessableEntityResponse
class SetXAnalyticsOptInUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of SetXAnalyticsOptInUnprocessableEntityResponse
class SetXAnalyticsOptInUnprocessableEntityResponse_CommandIdReused(
    CommandIdReusedEncoded
):
    pass


# Union type for SetXAnalyticsOptInUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
SetXAnalyticsOptInUnprocessableEntityResponse = Union[
    ConnectionNotFoundEncoded,
    ConnectionDisconnectedEncoded,
    XPlatformOnlyEncoded,
    ConsistencyTimeoutEncodedData,
    CommandIdReusedEncoded,
]
# TypeAdapter for runtime validation of SetXAnalyticsOptInUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

SetXAnalyticsOptInUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    SetXAnalyticsOptInUnprocessableEntityResponse
)
