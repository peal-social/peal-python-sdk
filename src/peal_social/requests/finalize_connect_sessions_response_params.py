from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .connect_session_params import ConnectSessionParams

FinalizeConnectSessionsResponseParams = TypedDict(
    "FinalizeConnectSessionsResponseParams",
    {
        "data": "ConnectSessionParams",
    },
)
