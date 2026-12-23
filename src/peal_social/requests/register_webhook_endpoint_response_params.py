from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .stream_commit_params import StreamCommitParams
    from .register_webhook_endpoint_response_reply_params import (
        RegisterWebhookEndpointResponseReplyParams,
    )

RegisterWebhookEndpointResponseParams = TypedDict(
    "RegisterWebhookEndpointResponseParams",
    {
        "commits": "List[StreamCommitParams]",
        "reply": "RegisterWebhookEndpointResponseReplyParams",
        "sig": "NotRequired[str]",
        "stream": "str",
        "version": "int",
    },
)
