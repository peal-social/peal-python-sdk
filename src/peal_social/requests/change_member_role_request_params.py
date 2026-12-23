from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import ConsistencyMode
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .change_member_role_input_params import ChangeMemberRoleInputParams

ChangeMemberRoleRequestParams = TypedDict(
    "ChangeMemberRoleRequestParams",
    {
        "commandId": "NotRequired[str]",
        "consistency": "NotRequired[ConsistencyMode]",
        "input": "ChangeMemberRoleInputParams",
    },
)
