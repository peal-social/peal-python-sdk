from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .stream_commit import StreamCommit


class RegisterWebhookEndpointResponseReply(BaseModel):
    """RegisterWebhookEndpointResponseReply

    :param endpoint_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type endpoint_id: str
    """

    endpoint_id: str = Field(
        validation_alias="endpointId",
        serialization_alias="endpointId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )


class RegisterWebhookEndpointResponse(BaseModel):
    """Commit receipt and typed reply returned by RegisterWebhookEndpoint.

    :param commits: All event streams touched by this command.
    :type commits: List[StreamCommit]
    :param reply: reply
    :type reply: RegisterWebhookEndpointResponseReply
    :param sig: Optional signed consistency token., defaults to None
    :type sig: str, optional
    :param stream: Primary aggregate stream identifier.
    :type stream: str
    :param version: Committed monotonic stream version.
    :type version: int
    """

    commits: List[StreamCommit] = Field(
        description="All event streams touched by this command."
    )
    reply: RegisterWebhookEndpointResponseReply
    sig: Optional[str] = Field(
        default=None, description="Optional signed consistency token."
    )
    stream: str = Field(description="Primary aggregate stream identifier.")
    version: int = Field(description="Committed monotonic stream version.")
