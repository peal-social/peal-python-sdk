from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import ConsistencyMode
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .erase_workspace_input_params import EraseWorkspaceInputParams

EraseWorkspaceRequestParams = TypedDict(
    "EraseWorkspaceRequestParams",
    {
        "commandId": "NotRequired[str]",
        "consistency": "NotRequired[ConsistencyMode]",
        "input": "EraseWorkspaceInputParams",
    },
)
