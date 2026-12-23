from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .update_post_input_parts_item_params import UpdatePostInputPartsItemParams
    from .update_post_input_targets_item_params import UpdatePostInputTargetsItemParams

UpdatePostInputParams = TypedDict(
    "UpdatePostInputParams",
    {
        "parts": "List[UpdatePostInputPartsItemParams]",
        "postId": "str",
        "targets": "List[UpdatePostInputTargetsItemParams]",
        "title": "NotRequired[str]",
        "workspaceId": "str",
    },
)
