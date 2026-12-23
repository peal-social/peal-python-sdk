from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .configure_queue_slots_input_slots_item_params import (
        ConfigureQueueSlotsInputSlotsItemParams,
    )

ConfigureQueueSlotsInputParams = TypedDict(
    "ConfigureQueueSlotsInputParams",
    {
        "slots": "List[ConfigureQueueSlotsInputSlotsItemParams]",
        "timeZone": "str",
        "workspaceId": "str",
    },
)
