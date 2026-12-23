from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel


class ListWebhooksResponseEndpointsValue(BaseModel):
    """ListWebhooksResponseEndpointsValue

    :param created_at: created_at
    :type created_at: str
    :param events: events
    :type events: List[str]
    :param url: url
    :type url: str
    """

    created_at: str = Field(
        validation_alias="createdAt", serialization_alias="createdAt"
    )
    events: List[str]
    url: str


class ListWebhooksResponse(BaseModel):
    """ListWebhooksResponse

    :param endpoints: endpoints
    :type endpoints: Dict[str, ListWebhooksResponseEndpointsValue]
    """

    endpoints: Dict[str, ListWebhooksResponseEndpointsValue]
