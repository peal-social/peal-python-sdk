from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

RegisterWebhookEndpointInputEventsItem = typing.Union[
    typing.Literal[
        "post.scheduled",
        "post.published",
        "post.failed",
        "post.unconfirmed",
        "post.partial",
        "post.finished",
        "review.batch_created",
        "review.decision_recorded",
        "social_account.connected",
        "social_account.disconnected",
        "social_account.reconnect_required",
        "connection.connected",
        "connection.revoked",
        "connection.reauth_required",
        "media.ready",
        "ad_change.proposed",
        "ad_change.updated",
        "ad_change.approved",
        "ad_change.verified",
        "ad_change.failed",
        "ad_change.rejected",
        "ad_change.rolled_back",
        "analytics.synced",
    ],
    typing.Any,
]


class RegisterWebhookEndpointInput(BaseModel):
    """RegisterWebhookEndpointInput

    :param endpoint_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type endpoint_id: str
    :param events: events
    :type events: List[RegisterWebhookEndpointInputEventsItem]
    :param secret: secret
    :type secret: str
    :param url: url
    :type url: str
    :param workspace_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type workspace_id: str
    """

    endpoint_id: str = Field(
        validation_alias="endpointId",
        serialization_alias="endpointId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    events: List[RegisterWebhookEndpointInputEventsItem]
    secret: str
    url: str
    workspace_id: str = Field(
        validation_alias="workspaceId",
        serialization_alias="workspaceId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
