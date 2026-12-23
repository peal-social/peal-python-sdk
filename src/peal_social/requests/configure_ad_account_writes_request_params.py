from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import ConsistencyMode
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .configure_ad_account_writes_input_params import (
        ConfigureAdAccountWritesInputParams,
    )

ConfigureAdAccountWritesRequestParams = TypedDict(
    "ConfigureAdAccountWritesRequestParams",
    {
        "commandId": "NotRequired[str]",
        "consistency": "NotRequired[ConsistencyMode]",
        "input": "ConfigureAdAccountWritesInputParams",
    },
)
