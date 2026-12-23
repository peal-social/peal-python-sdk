from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .test_webhook_delivery_response_params import TestWebhookDeliveryResponseParams

SendTestWebhooksResponseParams = TypedDict(
    "SendTestWebhooksResponseParams",
    {
        "data": "TestWebhookDeliveryResponseParams",
    },
)
