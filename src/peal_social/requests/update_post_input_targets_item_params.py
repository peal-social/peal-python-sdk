from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import SocialPlatform
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .target_options_params import TargetOptionsParams
    from .update_post_input_targets_item_override_parts_item_params import (
        UpdatePostInputTargetsItemOverridePartsItemParams,
    )

UpdatePostInputTargetsItemParams = TypedDict(
    "UpdatePostInputTargetsItemParams",
    {
        "firstComment": "NotRequired[str]",
        "options": "NotRequired[TargetOptionsParams]",
        "overrideParts": "NotRequired[List[UpdatePostInputTargetsItemOverridePartsItemParams]]",
        "platform": "SocialPlatform",
        "socialAccountId": "str",
        "targetId": "str",
    },
)
