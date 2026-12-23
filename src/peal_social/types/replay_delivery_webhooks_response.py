from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .replay_webhook_delivery_response import ReplayWebhookDeliveryResponse


class ReplayDeliveryWebhooksResponse(BaseModel):
    """ReplayDeliveryWebhooksResponse

    :param data: Confirmation that a quarantined DLQ webhook delivery was queued for replay.
    :type data: ReplayWebhookDeliveryResponse
    """

    data: ReplayWebhookDeliveryResponse = Field(
        description="Confirmation that a quarantined DLQ webhook delivery was queued for replay."
    )
