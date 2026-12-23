from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import SocialPlatform
from ..types import GetPostsResponsePostsValueTargetsItemStatus
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .target_options_params import TargetOptionsParams
    from .get_posts_response_posts_value_targets_item_override_parts_item_params import (
        GetPostsResponsePostsValueTargetsItemOverridePartsItemParams,
    )

GetPostsResponsePostsValueTargetsItemParams = TypedDict(
    "GetPostsResponsePostsValueTargetsItemParams",
    {
        "firstComment": "NotRequired[str]",
        "options": "NotRequired[TargetOptionsParams]",
        "overrideParts": "NotRequired[List[GetPostsResponsePostsValueTargetsItemOverridePartsItemParams]]",
        "platform": "SocialPlatform",
        "socialAccountId": "str",
        "targetId": "str",
        "status": "NotRequired[GetPostsResponsePostsValueTargetsItemStatus]",
    },
)
