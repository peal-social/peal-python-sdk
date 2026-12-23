from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .retry_post_target_response_params import RetryPostTargetResponseParams

RetryTargetPostsResponseParams = TypedDict(
    "RetryTargetPostsResponseParams",
    {
        "data": "RetryPostTargetResponseParams",
    },
)
