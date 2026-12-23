from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class SendTestWebhookRequest(BaseModel):
    """Optional event type override when sending a synthetic test webhook ping.

    :param event_type: event_type, defaults to None
    :type event_type: str, optional
    """

    event_type: Optional[str] = Field(
        validation_alias="eventType", serialization_alias="eventType", default=None
    )
