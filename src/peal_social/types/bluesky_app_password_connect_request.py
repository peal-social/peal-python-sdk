from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class BlueskyAppPasswordConnectRequest(BaseModel):
    """Request payload to connect a Bluesky account via an App Password.

    :param app_password: app_password
    :type app_password: str
    :param identifier: identifier
    :type identifier: str
    :param profile_id: profile_id, defaults to None
    :type profile_id: str, optional
    :param service_url: service_url, defaults to None
    :type service_url: str, optional
    """

    app_password: str = Field(
        validation_alias="appPassword", serialization_alias="appPassword"
    )
    identifier: str
    profile_id: Optional[str] = Field(
        validation_alias="profileId", serialization_alias="profileId", default=None
    )
    service_url: Optional[str] = Field(
        validation_alias="serviceUrl", serialization_alias="serviceUrl", default=None
    )
