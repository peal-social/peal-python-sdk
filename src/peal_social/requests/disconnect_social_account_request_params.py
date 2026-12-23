from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import ConsistencyMode
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .disconnect_social_account_input_params import (
        DisconnectSocialAccountInputParams,
    )

DisconnectSocialAccountRequestParams = TypedDict(
    "DisconnectSocialAccountRequestParams",
    {
        "commandId": "NotRequired[str]",
        "consistency": "NotRequired[ConsistencyMode]",
        "input": "DisconnectSocialAccountInputParams",
    },
)
