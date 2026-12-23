from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import GetPostsResponsePostsValueStatus
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .get_posts_response_posts_value_parts_item_params import (
        GetPostsResponsePostsValuePartsItemParams,
    )
    from .get_posts_response_posts_value_targets_item_params import (
        GetPostsResponsePostsValueTargetsItemParams,
    )

GetPostsResponsePostsValueParams = TypedDict(
    "GetPostsResponsePostsValueParams",
    {
        "partCount": "int",
        "parts": "NotRequired[List[GetPostsResponsePostsValuePartsItemParams]]",
        "previewText": "str",
        "publishedAt": "NotRequired[str]",
        "scheduledAt": "str",
        "status": "GetPostsResponsePostsValueStatus",
        "targetCount": "int",
        "targets": "NotRequired[List[GetPostsResponsePostsValueTargetsItemParams]]",
        "timeZone": "NotRequired[str]",
        "title": "NotRequired[str]",
    },
)
