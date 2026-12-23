from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from .forbidden_encoded_params import ForbiddenEncodedParams
from .human_session_required_encoded_params import HumanSessionRequiredEncodedParams


ConfigureXGuardrailForbiddenResponseParams = Union[
    ForbiddenEncodedParams, HumanSessionRequiredEncodedParams
]
