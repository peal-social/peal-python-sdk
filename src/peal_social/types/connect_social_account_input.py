from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .social_login_kind import SocialLoginKind
from .social_platform import SocialPlatform


class ConnectSocialAccountInput(BaseModel):
    """ConnectSocialAccountInput

    :param display_name: display_name
    :type display_name: str
    :param external_account_id: external_account_id
    :type external_account_id: str
    :param handle: handle
    :type handle: str
    :param login_kind: login_kind
    :type login_kind: SocialLoginKind
    :param platform: One of the 8 social publishing networks natively supported by Peal.
    :type platform: SocialPlatform
    :param profile_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens, defaults to None
    :type profile_id: str, optional
    :param social_account_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type social_account_id: str
    :param token_expires_at: token_expires_at
    :type token_expires_at: str
    :param vault_ref: vault_ref
    :type vault_ref: str
    :param workspace_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type workspace_id: str
    """

    display_name: str = Field(
        validation_alias="displayName", serialization_alias="displayName"
    )
    external_account_id: str = Field(
        validation_alias="externalAccountId", serialization_alias="externalAccountId"
    )
    handle: str
    login_kind: Optional[SocialLoginKind] = Field(
        validation_alias="loginKind", serialization_alias="loginKind"
    )
    platform: SocialPlatform = Field(
        description="One of the 8 social publishing networks natively supported by Peal."
    )
    profile_id: Optional[str] = Field(
        validation_alias="profileId",
        serialization_alias="profileId",
        default=None,
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    social_account_id: str = Field(
        validation_alias="socialAccountId",
        serialization_alias="socialAccountId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    token_expires_at: Optional[str] = Field(
        validation_alias="tokenExpiresAt", serialization_alias="tokenExpiresAt"
    )
    vault_ref: str = Field(validation_alias="vaultRef", serialization_alias="vaultRef")
    workspace_id: str = Field(
        validation_alias="workspaceId",
        serialization_alias="workspaceId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
