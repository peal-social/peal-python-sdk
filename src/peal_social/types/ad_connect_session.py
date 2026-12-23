from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .ad_network import AdNetwork

AdConnectSessionStatus = typing.Union[typing.Literal["pending"], typing.Any]


class AdConnectSession(BaseModel):
    """Short-lived interactive paid ad account OAuth connect session.

    :param connect_url: connect_url
    :type connect_url: str
    :param expires_at: expires_at
    :type expires_at: str
    :param id: id
    :type id: str
    :param network: The ad network.
    :type network: AdNetwork
    :param status: status
    :type status: AdConnectSessionStatus
    """

    connect_url: str = Field(
        validation_alias="connectUrl", serialization_alias="connectUrl"
    )
    expires_at: str = Field(
        validation_alias="expiresAt", serialization_alias="expiresAt"
    )
    id: str
    network: AdNetwork = Field(description="The ad network.")
    status: AdConnectSessionStatus = Field(default="pending")
