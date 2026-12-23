from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class SchedulePostInput(BaseModel):
    """SchedulePostInput

    :param post_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type post_id: str
    :param scheduled_at: scheduled_at
    :type scheduled_at: str
    :param time_zone: time_zone
    :type time_zone: str
    :param workspace_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type workspace_id: str
    """

    post_id: str = Field(
        validation_alias="postId",
        serialization_alias="postId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    scheduled_at: str = Field(
        validation_alias="scheduledAt", serialization_alias="scheduledAt"
    )
    time_zone: str = Field(validation_alias="timeZone", serialization_alias="timeZone")
    workspace_id: str = Field(
        validation_alias="workspaceId",
        serialization_alias="workspaceId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
