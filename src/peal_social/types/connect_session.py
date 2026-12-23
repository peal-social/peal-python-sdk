from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .credentials_mode import CredentialsMode
from .social_platform import SocialPlatform


class ConnectSessionCandidatesItem(BaseModel):
    """ConnectSessionCandidatesItem

    :param display_name: display_name
    :type display_name: str
    :param external_account_id: external_account_id
    :type external_account_id: str
    :param handle: handle
    :type handle: str
    """

    display_name: str = Field(
        validation_alias="displayName", serialization_alias="displayName"
    )
    external_account_id: str = Field(
        validation_alias="externalAccountId", serialization_alias="externalAccountId"
    )
    handle: str


ConnectSessionStatus = typing.Union[
    typing.Literal["pending", "awaiting_selection", "completed", "failed", "expired"],
    typing.Any,
]


class ConnectSession(BaseModel):
    """Short-lived white-label `/connect/:token` social OAuth session.

    :param candidates: candidates
    :type candidates: List[ConnectSessionCandidatesItem]
    :param connect_url: connect_url
    :type connect_url: str
    :param created_at: created_at
    :type created_at: str
    :param credentials_mode: Credential provisioning mode: managed OAuth app, bring-your-own OAuth credentials, or Bluesky app password.
    :type credentials_mode: CredentialsMode
    :param expires_at: expires_at
    :type expires_at: str
    :param headless: headless
    :type headless: bool
    :param id: id
    :type id: str
    :param platform: One of the 8 social publishing networks natively supported by Peal.
    :type platform: SocialPlatform
    :param profile_id: profile_id
    :type profile_id: str
    :param redirect_url: redirect_url
    :type redirect_url: str
    :param scopes: scopes
    :type scopes: List[str]
    :param selected_account_ids: selected_account_ids
    :type selected_account_ids: List[str]
    :param status: status
    :type status: ConnectSessionStatus
    :param updated_at: updated_at
    :type updated_at: str
    """

    candidates: List[ConnectSessionCandidatesItem]
    connect_url: str = Field(
        validation_alias="connectUrl", serialization_alias="connectUrl"
    )
    created_at: str = Field(
        validation_alias="createdAt", serialization_alias="createdAt"
    )
    credentials_mode: CredentialsMode = Field(
        validation_alias="credentialsMode",
        serialization_alias="credentialsMode",
        description="Credential provisioning mode: managed OAuth app, bring-your-own OAuth credentials, or Bluesky app password.",
    )
    expires_at: str = Field(
        validation_alias="expiresAt", serialization_alias="expiresAt"
    )
    headless: bool
    id: str
    platform: SocialPlatform = Field(
        description="One of the 8 social publishing networks natively supported by Peal."
    )
    profile_id: str = Field(
        validation_alias="profileId", serialization_alias="profileId"
    )
    redirect_url: str = Field(
        validation_alias="redirectUrl", serialization_alias="redirectUrl"
    )
    scopes: List[str]
    selected_account_ids: List[str] = Field(
        validation_alias="selectedAccountIds", serialization_alias="selectedAccountIds"
    )
    status: ConnectSessionStatus
    updated_at: str = Field(
        validation_alias="updatedAt", serialization_alias="updatedAt"
    )
