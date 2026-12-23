from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import ConsistencyMode
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .cancel_subscription_input_params import CancelSubscriptionInputParams

CancelSubscriptionRequestParams = TypedDict(
    "CancelSubscriptionRequestParams",
    {
        "commandId": "NotRequired[str]",
        "consistency": "NotRequired[ConsistencyMode]",
        "input": "CancelSubscriptionInputParams",
    },
)
