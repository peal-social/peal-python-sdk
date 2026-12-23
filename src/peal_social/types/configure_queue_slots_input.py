from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class ConfigureQueueSlotsInputSlotsItemTime(BaseModel):
    """ConfigureQueueSlotsInputSlotsItemTime

    :param hour: hour
    :type hour: int
    :param minute: minute
    :type minute: int
    """

    hour: int
    minute: int


class ConfigureQueueSlotsInputSlotsItem(BaseModel):
    """ConfigureQueueSlotsInputSlotsItem

    :param day_of_week: day_of_week
    :type day_of_week: int
    :param time: time
    :type time: ConfigureQueueSlotsInputSlotsItemTime
    """

    day_of_week: int = Field(
        validation_alias="dayOfWeek", serialization_alias="dayOfWeek"
    )
    time: ConfigureQueueSlotsInputSlotsItemTime


class ConfigureQueueSlotsInput(BaseModel):
    """ConfigureQueueSlotsInput

    :param slots: slots
    :type slots: List[ConfigureQueueSlotsInputSlotsItem]
    :param time_zone: time_zone
    :type time_zone: str
    :param workspace_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type workspace_id: str
    """

    slots: List[ConfigureQueueSlotsInputSlotsItem]
    time_zone: str = Field(validation_alias="timeZone", serialization_alias="timeZone")
    workspace_id: str = Field(
        validation_alias="workspaceId",
        serialization_alias="workspaceId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
