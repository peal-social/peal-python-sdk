from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .create_post_input_parts_item_params import CreatePostInputPartsItemParams
    from .create_post_input_targets_item_params import CreatePostInputTargetsItemParams

CreatePostInputParams = TypedDict(
    "CreatePostInputParams",
    {
        "idempotencyKey": "str",
        "parts": "List[CreatePostInputPartsItemParams]",
        "postId": "str",
        "targets": "List[CreatePostInputTargetsItemParams]",
        "title": "NotRequired[str]",
        "workspaceId": "str",
    },
)
