from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import ApiScope


GetKeysWorkspacesResponseApiKeysValueParams = TypedDict(
    "GetKeysWorkspacesResponseApiKeysValueParams",
    {
        "label": "str",
        "prefix": "str",
        "scopes": "List[ApiScope]",
    },
)
