from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .get_slots_queues_response_slots_item_params import (
        GetSlotsQueuesResponseSlotsItemParams,
    )

GetSlotsQueuesResponseParams = TypedDict(
    "GetSlotsQueuesResponseParams",
    {
        "slots": "List[GetSlotsQueuesResponseSlotsItemParams]",
        "timeZone": "str",
    },
)
