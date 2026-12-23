from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import ConsistencyMode
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .revoke_webhook_endpoint_input_params import RevokeWebhookEndpointInputParams

RevokeWebhookEndpointRequestParams = TypedDict(
    "RevokeWebhookEndpointRequestParams",
    {
        "commandId": "NotRequired[str]",
        "consistency": "NotRequired[ConsistencyMode]",
        "input": "RevokeWebhookEndpointInputParams",
    },
)
