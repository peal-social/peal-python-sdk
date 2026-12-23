from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import ReplayWebhookDeliveryResponseStatus


ReplayWebhookDeliveryResponseParams = TypedDict(
    "ReplayWebhookDeliveryResponseParams",
    {
        "deliveryId": "str",
        "endpointId": "str",
        "replayedAt": "str",
        "status": "ReplayWebhookDeliveryResponseStatus",
    },
)
