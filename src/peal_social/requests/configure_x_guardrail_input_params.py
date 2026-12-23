from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import XBillingMode


ConfigureXGuardrailInputParams = TypedDict(
    "ConfigureXGuardrailInputParams",
    {
        "mode": "XBillingMode",
        "monthlyCapCents": "int",
        "workspaceId": "str",
    },
)
