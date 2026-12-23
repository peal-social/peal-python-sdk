from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .retry_post_target_response import RetryPostTargetResponse


class RetryTargetPostsResponse(BaseModel):
    """RetryTargetPostsResponse

    :param data: Queued retry confirmation for a single failed delivery target.
    :type data: RetryPostTargetResponse
    """

    data: RetryPostTargetResponse = Field(
        description="Queued retry confirmation for a single failed delivery target."
    )
