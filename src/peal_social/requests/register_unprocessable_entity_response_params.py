from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from .webhook_already_exists_encoded_params import WebhookAlreadyExistsEncodedParams
from .empty_webhook_events_encoded_params import EmptyWebhookEventsEncodedParams
from .consistency_timeout_encoded_params import ConsistencyTimeoutEncodedParams
from .command_id_reused_encoded_params import CommandIdReusedEncodedParams


RegisterUnprocessableEntityResponseParams = Union[
    WebhookAlreadyExistsEncodedParams,
    EmptyWebhookEventsEncodedParams,
    ConsistencyTimeoutEncodedParams,
    CommandIdReusedEncodedParams,
]
