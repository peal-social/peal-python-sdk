from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .ad_network import AdNetwork


class CreateAdConnectSessionRequest(BaseModel):
    """Human-session request to start an interactive paid ad account OAuth session.

    :param network: The ad network.
    :type network: AdNetwork
    :param profile_id: profile_id, defaults to None
    :type profile_id: str, optional
    :param redirect_url: redirect_url
    :type redirect_url: str
    """

    network: AdNetwork = Field(description="The ad network.")
    profile_id: Optional[str] = Field(
        validation_alias="profileId", serialization_alias="profileId", default=None
    )
    redirect_url: str = Field(
        validation_alias="redirectUrl", serialization_alias="redirectUrl"
    )
