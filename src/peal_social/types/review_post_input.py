from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

ReviewPostInputDecision = typing.Union[
    typing.Literal["approved", "changesRequested"], typing.Any
]


class ReviewPostInput(BaseModel):
    """ReviewPostInput

    :param comment: comment
    :type comment: str
    :param decision: decision
    :type decision: ReviewPostInputDecision
    :param post_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type post_id: str
    :param reviewer_name: reviewer_name
    :type reviewer_name: str
    :param workspace_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type workspace_id: str
    """

    comment: Optional[str]
    decision: ReviewPostInputDecision
    post_id: str = Field(
        validation_alias="postId",
        serialization_alias="postId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    reviewer_name: str = Field(
        validation_alias="reviewerName", serialization_alias="reviewerName"
    )
    workspace_id: str = Field(
        validation_alias="workspaceId",
        serialization_alias="workspaceId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
