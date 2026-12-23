from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .social_platform import SocialPlatform

CreateConnectSessionRequestCredentialsMode = typing.Union[
    typing.Literal["managed_oauth", "byo_credentials"], typing.Any
]


class CreateConnectSessionRequest(BaseModel):
    """Request payload to mint a short-lived social `/connect/:token` OAuth session.

    :param credentials_mode: credentials_mode, defaults to None
    :type credentials_mode: CreateConnectSessionRequestCredentialsMode, optional
    :param headless: headless, defaults to None
    :type headless: bool, optional
    :param platform: One of the 8 social publishing networks natively supported by Peal.
    :type platform: SocialPlatform
    :param profile_id: profile_id
    :type profile_id: str
    :param redirect_url: redirect_url
    :type redirect_url: str
    :param scopes: scopes, defaults to None
    :type scopes: List[str], optional
    :param ttl_seconds: ttl_seconds, defaults to None
    :type ttl_seconds: int, optional
    """

    credentials_mode: Optional[CreateConnectSessionRequestCredentialsMode] = Field(
        validation_alias="credentialsMode",
        serialization_alias="credentialsMode",
        default=None,
    )
    headless: Optional[bool] = Field(default=None)
    platform: SocialPlatform = Field(
        description="One of the 8 social publishing networks natively supported by Peal."
    )
    profile_id: str = Field(
        validation_alias="profileId", serialization_alias="profileId"
    )
    redirect_url: str = Field(
        validation_alias="redirectUrl", serialization_alias="redirectUrl"
    )
    scopes: Optional[List[str]] = Field(default=None)
    ttl_seconds: Optional[int] = Field(
        validation_alias="ttlSeconds", serialization_alias="ttlSeconds", default=None
    )
