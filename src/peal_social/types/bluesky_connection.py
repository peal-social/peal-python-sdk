from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

BlueskyConnectionCredentialsMode = typing.Union[
    typing.Literal["app_password"], typing.Any
]

BlueskyConnectionPlatform = typing.Union[typing.Literal["bluesky"], typing.Any]

BlueskyConnectionStatus = typing.Union[typing.Literal["active"], typing.Any]


class BlueskyConnection(BaseModel):
    """Connected Bluesky account summary backed by encrypted TokenVault credentials.

    :param credentials_mode: credentials_mode
    :type credentials_mode: BlueskyConnectionCredentialsMode
    :param external_account_id: external_account_id
    :type external_account_id: str
    :param handle: handle
    :type handle: str
    :param id: id
    :type id: str
    :param platform: platform
    :type platform: BlueskyConnectionPlatform
    :param profile_id: profile_id
    :type profile_id: str
    :param service_url: service_url
    :type service_url: str
    :param status: status
    :type status: BlueskyConnectionStatus
    """

    credentials_mode: BlueskyConnectionCredentialsMode = Field(
        validation_alias="credentialsMode",
        serialization_alias="credentialsMode",
        default="app_password",
    )
    external_account_id: str = Field(
        validation_alias="externalAccountId", serialization_alias="externalAccountId"
    )
    handle: str
    id: str
    platform: BlueskyConnectionPlatform = Field(default="bluesky")
    profile_id: Optional[str] = Field(
        validation_alias="profileId", serialization_alias="profileId"
    )
    service_url: str = Field(
        validation_alias="serviceUrl", serialization_alias="serviceUrl"
    )
    status: BlueskyConnectionStatus = Field(default="active")
