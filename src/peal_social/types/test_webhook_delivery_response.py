from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

TestWebhookDeliveryResponseStatus = typing.Union[
    typing.Literal["queued", "delivered", "failed"], typing.Any
]


class TestWebhookDeliveryResponse(BaseModel):
    """Result of dispatching a synthetic Standard Webhooks test delivery.

    :param delivery_id: delivery_id
    :type delivery_id: str
    :param endpoint_id: endpoint_id
    :type endpoint_id: str
    :param event_type: event_type
    :type event_type: str
    :param status: status
    :type status: TestWebhookDeliveryResponseStatus
    :param status_code: status_code
    :type status_code: int
    """

    delivery_id: str = Field(
        validation_alias="deliveryId", serialization_alias="deliveryId"
    )
    endpoint_id: str = Field(
        validation_alias="endpointId", serialization_alias="endpointId"
    )
    event_type: str = Field(
        validation_alias="eventType", serialization_alias="eventType"
    )
    status: TestWebhookDeliveryResponseStatus
    status_code: Optional[int] = Field(
        validation_alias="statusCode", serialization_alias="statusCode"
    )
