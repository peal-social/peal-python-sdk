from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import ConsistencyMode
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .approve_ad_change_input_params import ApproveAdChangeInputParams

ApproveAdChangeRequestParams = TypedDict(
    "ApproveAdChangeRequestParams",
    {
        "commandId": "NotRequired[str]",
        "consistency": "NotRequired[ConsistencyMode]",
        "input": "ApproveAdChangeInputParams",
    },
)
