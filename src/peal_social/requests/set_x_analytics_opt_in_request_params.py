from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import ConsistencyMode
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .set_x_analytics_opt_in_input_params import SetXAnalyticsOptInInputParams

SetXAnalyticsOptInRequestParams = TypedDict(
    "SetXAnalyticsOptInRequestParams",
    {
        "commandId": "NotRequired[str]",
        "consistency": "NotRequired[ConsistencyMode]",
        "input": "SetXAnalyticsOptInInputParams",
    },
)
