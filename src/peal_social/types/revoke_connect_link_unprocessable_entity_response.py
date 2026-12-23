from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .connect_link_not_found_encoded import ConnectLinkNotFoundEncoded
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of RevokeConnectLinkUnprocessableEntityResponse
class RevokeConnectLinkUnprocessableEntityResponse_ConnectLinkNotFound(
    ConnectLinkNotFoundEncoded
):
    pass


# fernMode variant type for a shared-component member of RevokeConnectLinkUnprocessableEntityResponse
class RevokeConnectLinkUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of RevokeConnectLinkUnprocessableEntityResponse
class RevokeConnectLinkUnprocessableEntityResponse_CommandIdReused(
    CommandIdReusedEncoded
):
    pass


# Union type for RevokeConnectLinkUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
RevokeConnectLinkUnprocessableEntityResponse = Union[
    ConnectLinkNotFoundEncoded, ConsistencyTimeoutEncodedData, CommandIdReusedEncoded
]
# TypeAdapter for runtime validation of RevokeConnectLinkUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

RevokeConnectLinkUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    RevokeConnectLinkUnprocessableEntityResponse
)
