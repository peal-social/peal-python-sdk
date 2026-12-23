from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .forbidden_encoded import ForbiddenEncodedData
from .human_session_required_encoded import HumanSessionRequiredEncoded


# fernMode variant type for a shared-component member of RevokeConnectLinkForbiddenResponse
class RevokeConnectLinkForbiddenResponse_Forbidden(ForbiddenEncodedData):
    pass


# fernMode variant type for a shared-component member of RevokeConnectLinkForbiddenResponse
class RevokeConnectLinkForbiddenResponse_HumanSessionRequired(
    HumanSessionRequiredEncoded
):
    pass


# Union type for RevokeConnectLinkForbiddenResponse
# Pydantic will attempt to validate against each type in order
RevokeConnectLinkForbiddenResponse = Union[
    ForbiddenEncodedData, HumanSessionRequiredEncoded
]
# TypeAdapter for runtime validation of RevokeConnectLinkForbiddenResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

RevokeConnectLinkForbiddenResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    RevokeConnectLinkForbiddenResponse
)
