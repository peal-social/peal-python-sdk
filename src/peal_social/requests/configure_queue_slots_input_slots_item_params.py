from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .configure_queue_slots_input_slots_item_time_params import (
        ConfigureQueueSlotsInputSlotsItemTimeParams,
    )

ConfigureQueueSlotsInputSlotsItemParams = TypedDict(
    "ConfigureQueueSlotsInputSlotsItemParams",
    {
        "dayOfWeek": "int",
        "time": "ConfigureQueueSlotsInputSlotsItemTimeParams",
    },
)
