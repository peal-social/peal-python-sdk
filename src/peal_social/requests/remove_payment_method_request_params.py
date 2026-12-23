from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import ConsistencyMode
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .remove_payment_method_input_params import RemovePaymentMethodInputParams

RemovePaymentMethodRequestParams = TypedDict(
    "RemovePaymentMethodRequestParams",
    {
        "commandId": "NotRequired[str]",
        "consistency": "NotRequired[ConsistencyMode]",
        "input": "RemovePaymentMethodInputParams",
    },
)
