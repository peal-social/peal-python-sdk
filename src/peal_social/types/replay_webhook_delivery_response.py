from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

ReplayWebhookDeliveryResponseStatus = typing.Union[typing.Literal["queued"], typing.Any]


class ReplayWebhookDeliveryResponse(BaseModel):
    """Confirmation that a quarantined DLQ webhook delivery was queued for replay.

    :param delivery_id: delivery_id
    :type delivery_id: str
    :param endpoint_id: endpoint_id
    :type endpoint_id: str
    :param replayed_at: replayed_at
    :type replayed_at: str
    :param status: status
    :type status: ReplayWebhookDeliveryResponseStatus
    """

    delivery_id: str = Field(
        validation_alias="deliveryId", serialization_alias="deliveryId"
    )
    endpoint_id: str = Field(
        validation_alias="endpointId", serialization_alias="endpointId"
    )
    replayed_at: str = Field(
        validation_alias="replayedAt", serialization_alias="replayedAt"
    )
    status: ReplayWebhookDeliveryResponseStatus = Field(default="queued")
