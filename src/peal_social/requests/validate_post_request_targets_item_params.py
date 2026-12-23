from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import SocialPlatform
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .target_options_params import TargetOptionsParams

ValidatePostRequestTargetsItemParams = TypedDict(
    "ValidatePostRequestTargetsItemParams",
    {
        "options": "NotRequired[TargetOptionsParams]",
        "platform": "SocialPlatform",
        "targetId": "str",
    },
)
