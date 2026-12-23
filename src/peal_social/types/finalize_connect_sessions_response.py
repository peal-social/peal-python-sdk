from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .connect_session import ConnectSession


class FinalizeConnectSessionsResponse(BaseModel):
    """FinalizeConnectSessionsResponse

    :param data: Short-lived white-label `/connect/:token` social OAuth session.
    :type data: ConnectSession
    """

    data: ConnectSession = Field(
        description="Short-lived white-label `/connect/:token` social OAuth session."
    )
