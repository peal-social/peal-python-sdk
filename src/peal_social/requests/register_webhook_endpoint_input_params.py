from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import RegisterWebhookEndpointInputEventsItem


RegisterWebhookEndpointInputParams = TypedDict(
    "RegisterWebhookEndpointInputParams",
    {
        "endpointId": "str",
        "events": "List[RegisterWebhookEndpointInputEventsItem]",
        "secret": "str",
        "url": "str",
        "workspaceId": "str",
    },
)
