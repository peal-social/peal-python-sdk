from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .test_webhook_delivery_response import TestWebhookDeliveryResponse


class SendTestWebhooksResponse(BaseModel):
    """SendTestWebhooksResponse

    :param data: Result of dispatching a synthetic Standard Webhooks test delivery.
    :type data: TestWebhookDeliveryResponse
    """

    data: TestWebhookDeliveryResponse = Field(
        description="Result of dispatching a synthetic Standard Webhooks test delivery."
    )
