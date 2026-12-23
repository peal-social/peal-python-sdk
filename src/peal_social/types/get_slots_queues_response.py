from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class GetSlotsQueuesResponseSlotsItemTime(BaseModel):
    """GetSlotsQueuesResponseSlotsItemTime

    :param hour: hour
    :type hour: int
    :param minute: minute
    :type minute: int
    """

    hour: int
    minute: int


class GetSlotsQueuesResponseSlotsItem(BaseModel):
    """GetSlotsQueuesResponseSlotsItem

    :param day_of_week: day_of_week
    :type day_of_week: int
    :param time: time
    :type time: GetSlotsQueuesResponseSlotsItemTime
    """

    day_of_week: int = Field(
        validation_alias="dayOfWeek", serialization_alias="dayOfWeek"
    )
    time: GetSlotsQueuesResponseSlotsItemTime


class GetSlotsQueuesResponse(BaseModel):
    """GetSlotsQueuesResponse

    :param slots: slots
    :type slots: List[GetSlotsQueuesResponseSlotsItem]
    :param time_zone: time_zone
    :type time_zone: str
    """

    slots: List[GetSlotsQueuesResponseSlotsItem]
    time_zone: Optional[str] = Field(
        validation_alias="timeZone", serialization_alias="timeZone"
    )
