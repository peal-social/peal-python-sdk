from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import ConsistencyMode
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .connect_social_account_input_params import ConnectSocialAccountInputParams

ConnectSocialAccountRequestParams = TypedDict(
    "ConnectSocialAccountRequestParams",
    {
        "commandId": "NotRequired[str]",
        "consistency": "NotRequired[ConsistencyMode]",
        "input": "ConnectSocialAccountInputParams",
    },
)
