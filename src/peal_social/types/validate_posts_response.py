from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .validate_post_response import ValidatePostResponse


class ValidatePostsResponse(BaseModel):
    """ValidatePostsResponse

    :param data: Pre-flight validation report without mutating state or dispatching upstream calls.
    :type data: ValidatePostResponse
    """

    data: ValidatePostResponse = Field(
        description="Pre-flight validation report without mutating state or dispatching upstream calls."
    )
