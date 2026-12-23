from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .bluesky_connection import BlueskyConnection


class ConnectBlueskyAppPasswordConnectionsResponse(BaseModel):
    """ConnectBlueskyAppPasswordConnectionsResponse

    :param data: Connected Bluesky account summary backed by encrypted TokenVault credentials.
    :type data: BlueskyConnection
    """

    data: BlueskyConnection = Field(
        description="Connected Bluesky account summary backed by encrypted TokenVault credentials."
    )
