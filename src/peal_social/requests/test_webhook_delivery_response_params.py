from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import TestWebhookDeliveryResponseStatus


TestWebhookDeliveryResponseParams = TypedDict(
    "TestWebhookDeliveryResponseParams",
    {
        "deliveryId": "str",
        "endpointId": "str",
        "eventType": "str",
        "status": "TestWebhookDeliveryResponseStatus",
        "statusCode": "int",
    },
)
