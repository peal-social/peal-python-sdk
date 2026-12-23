from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .forbidden_encoded import ForbiddenEncodedData
from .human_session_required_encoded import HumanSessionRequiredEncoded


# fernMode variant type for a shared-component member of CreateForbiddenResponse
class CreateForbiddenResponse_Forbidden(ForbiddenEncodedData):
    pass


# fernMode variant type for a shared-component member of CreateForbiddenResponse
class CreateForbiddenResponse_HumanSessionRequired(HumanSessionRequiredEncoded):
    pass


# Union type for CreateForbiddenResponse
# Pydantic will attempt to validate against each type in order
CreateForbiddenResponse = Union[ForbiddenEncodedData, HumanSessionRequiredEncoded]
# TypeAdapter for runtime validation of CreateForbiddenResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

CreateForbiddenResponse_adapter: TypeAdapter[Any] = TypeAdapter(CreateForbiddenResponse)
