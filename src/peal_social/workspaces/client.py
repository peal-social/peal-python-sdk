from typing import Any, Optional, cast as _typing_cast, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.workspaces_create_unprocessable_entity_response import (
    WorkspacesCreateUnprocessableEntityResponse_adapter,
)
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types.utils.base_model import build_request_model
from ..types.revoke_invitation_unprocessable_entity_response import (
    RevokeInvitationUnprocessableEntityResponse_adapter,
)
from ..types.revoke_invitation_forbidden_response import (
    RevokeInvitationForbiddenResponse_adapter,
)
from ..types.revoke_api_key_unprocessable_entity_response import (
    RevokeApiKeyUnprocessableEntityResponse_adapter,
)
from ..types.revoke_api_key_forbidden_response import (
    RevokeApiKeyForbiddenResponse_adapter,
)
from ..types.rename_unprocessable_entity_response import (
    RenameUnprocessableEntityResponse_adapter,
)
from ..types.remove_member_unprocessable_entity_response import (
    RemoveMemberUnprocessableEntityResponse_adapter,
)
from ..types.remove_member_forbidden_response import (
    RemoveMemberForbiddenResponse_adapter,
)
from ..types.issue_api_key_unprocessable_entity_response import (
    IssueApiKeyUnprocessableEntityResponse_adapter,
)
from ..types.issue_api_key_forbidden_response import (
    IssueApiKeyForbiddenResponse_adapter,
)
from ..types.invite_member_unprocessable_entity_response import (
    InviteMemberUnprocessableEntityResponse_adapter,
)
from ..types.invite_member_forbidden_response import (
    InviteMemberForbiddenResponse_adapter,
)
from ..types.erase_unprocessable_entity_response import (
    EraseUnprocessableEntityResponse_adapter,
)
from ..types.erase_forbidden_response import EraseForbiddenResponse_adapter
from ..types.create_forbidden_response import CreateForbiddenResponse_adapter
from ..types.change_member_role_unprocessable_entity_response import (
    ChangeMemberRoleUnprocessableEntityResponse_adapter,
)
from ..types.change_member_role_forbidden_response import (
    ChangeMemberRoleForbiddenResponse_adapter,
)
from ..types.accept_invitation_unprocessable_entity_response import (
    AcceptInvitationUnprocessableEntityResponse_adapter,
)
from ..types.accept_invitation_forbidden_response import (
    AcceptInvitationForbiddenResponse_adapter,
)
from ..types import (
    AcceptInvitationForbiddenResponse,
    AcceptInvitationRequest,
    AcceptInvitationUnprocessableEntityResponse,
    ChangeMemberRoleForbiddenResponse,
    ChangeMemberRoleRequest,
    ChangeMemberRoleUnprocessableEntityResponse,
    CommandReceipt,
    ConsistencyMode,
    ConsistencyTimeoutEncoded,
    CreateForbiddenResponse,
    CreateWorkspaceRequest,
    CreateWorkspaceResponse,
    EraseForbiddenResponse,
    EraseUnprocessableEntityResponse,
    EraseWorkspaceRequest,
    ForbiddenEncoded,
    GetKeysWorkspacesResponse,
    GetMembersWorkspacesResponse,
    InviteMemberForbiddenResponse,
    InviteMemberRequest,
    InviteMemberUnprocessableEntityResponse,
    IssueApiKeyForbiddenResponse,
    IssueApiKeyRequest,
    IssueApiKeyResponse,
    IssueApiKeyUnprocessableEntityResponse,
    NotSignedInEncoded,
    RemoveMemberForbiddenResponse,
    RemoveMemberRequest,
    RemoveMemberUnprocessableEntityResponse,
    RenameUnprocessableEntityResponse,
    RenameWorkspaceRequest,
    RevokeApiKeyForbiddenResponse,
    RevokeApiKeyRequest,
    RevokeApiKeyUnprocessableEntityResponse,
    RevokeInvitationForbiddenResponse,
    RevokeInvitationRequest,
    RevokeInvitationUnprocessableEntityResponse,
    WorkspacesCreateUnprocessableEntityResponse,
)
from ..requests.revoke_invitation_input_params import RevokeInvitationInputParams
from ..requests.revoke_api_key_input_params import RevokeApiKeyInputParams
from ..requests.rename_workspace_input_params import RenameWorkspaceInputParams
from ..requests.remove_member_input_params import RemoveMemberInputParams
from ..requests.issue_api_key_input_params import IssueApiKeyInputParams
from ..requests.invite_member_input_params import InviteMemberInputParams
from ..requests.erase_workspace_input_params import EraseWorkspaceInputParams
from ..requests.create_workspace_input_params import CreateWorkspaceInputParams
from ..requests.change_member_role_input_params import ChangeMemberRoleInputParams
from ..requests.accept_invitation_input_params import AcceptInvitationInputParams
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import PealEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class WorkspacesClient(BaseService):
    """
    Fern-style resource client for WorkspacesClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._accept_invitation_config: SdkConfig = {}
        self._change_member_role_config: SdkConfig = {}
        self._create_config: SdkConfig = {}
        self._erase_config: SdkConfig = {}
        self._invite_member_config: SdkConfig = {}
        self._issue_api_key_config: SdkConfig = {}
        self._remove_member_config: SdkConfig = {}
        self._rename_config: SdkConfig = {}
        self._revoke_api_key_config: SdkConfig = {}
        self._revoke_invitation_config: SdkConfig = {}
        self._get_keys_config: SdkConfig = {}
        self._get_members_config: SdkConfig = {}

    def set_accept_invitation_config(self, config: SdkConfig):
        """
        Sets method-level configuration for accept_invitation.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._accept_invitation_config = config
        return self

    def set_change_member_role_config(self, config: SdkConfig):
        """
        Sets method-level configuration for change_member_role.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._change_member_role_config = config
        return self

    def set_create_config(self, config: SdkConfig):
        """
        Sets method-level configuration for create.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._create_config = config
        return self

    def set_erase_config(self, config: SdkConfig):
        """
        Sets method-level configuration for erase.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._erase_config = config
        return self

    def set_invite_member_config(self, config: SdkConfig):
        """
        Sets method-level configuration for invite_member.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._invite_member_config = config
        return self

    def set_issue_api_key_config(self, config: SdkConfig):
        """
        Sets method-level configuration for issue_api_key.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._issue_api_key_config = config
        return self

    def set_remove_member_config(self, config: SdkConfig):
        """
        Sets method-level configuration for remove_member.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._remove_member_config = config
        return self

    def set_rename_config(self, config: SdkConfig):
        """
        Sets method-level configuration for rename.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._rename_config = config
        return self

    def set_revoke_api_key_config(self, config: SdkConfig):
        """
        Sets method-level configuration for revoke_api_key.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._revoke_api_key_config = config
        return self

    def set_revoke_invitation_config(self, config: SdkConfig):
        """
        Sets method-level configuration for revoke_invitation.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._revoke_invitation_config = config
        return self

    def set_get_keys_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get_keys.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_keys_config = config
        return self

    def set_get_members_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get_members.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_members_config = config
        return self

    @property
    def with_raw_response(self) -> "RawWorkspacesClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawWorkspacesClient(self)

    @cast_models
    def accept_invitation(
        self,
        *,
        input: AcceptInvitationInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Union[ConsistencyMode, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CommandReceipt:
        """
        Adds the signed-in person to the workspace that invited them.

        Parameters
        ----------
        input : AcceptInvitationInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CommandReceipt
            Command accepted and committed to the event log.

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.workspaces.accept_invitation(
            input={
                "email": "email",
                "invitation_id": "invitationId",
                "user_id": "userId",
                "workspace_id": "workspaceId"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._accept_invitation_config, request_options
        )

        request_body = build_request_model(
            AcceptInvitationRequest,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(AcceptInvitationRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/AcceptInvitation",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            CommandReceipt,
            (
                None
                if response in (b"", "")
                else (
                    CommandReceipt.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CommandReceipt, response)
                )
            ),
        )

    @cast_models
    def change_member_role(
        self,
        *,
        input: ChangeMemberRoleInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CommandReceipt:
        """
        Makes a member an `owner`, `editor`, or `approver`. A workspace always keeps at least one owner.

        Parameters
        ----------
        input : ChangeMemberRoleInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CommandReceipt
            Command accepted and committed to the event log.

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.workspaces.change_member_role(
            input={
                "role": "owner",
                "user_id": "userId",
                "workspace_id": "workspaceId"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._change_member_role_config, request_options
        )

        request_body = build_request_model(
            ChangeMemberRoleRequest,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(ChangeMemberRoleRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/ChangeMemberRole",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            CommandReceipt,
            (
                None
                if response in (b"", "")
                else (
                    CommandReceipt.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CommandReceipt, response)
                )
            ),
        )

    @cast_models
    def create(
        self,
        *,
        input: CreateWorkspaceInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CreateWorkspaceResponse:
        """
        Creates a workspace owned by the signed-in person.

        Parameters
        ----------
        input : CreateWorkspaceInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateWorkspaceResponse
            Command accepted and committed to the event log.

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.workspaces.create(
            input={
                "name": "name",
                "owner_id": "ownerId",
                "slug": "slug",
                "time_zone": "timeZone",
                "workspace_id": "workspaceId"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._create_config, request_options
        )

        request_body = build_request_model(
            CreateWorkspaceRequest,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(CreateWorkspaceRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/CreateWorkspace",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            CreateWorkspaceResponse,
            (
                None
                if response in (b"", "")
                else (
                    CreateWorkspaceResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CreateWorkspaceResponse, response)
                )
            ),
        )

    @cast_models
    def erase(
        self,
        *,
        input: EraseWorkspaceInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CommandReceipt:
        """
        Permanently deletes the workspace with its posts, media, analytics, and account access. It can't be undone.

        Parameters
        ----------
        input : EraseWorkspaceInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CommandReceipt
            Command accepted and committed to the event log.

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.workspaces.erase(
            input={
                "workspace_id": "workspaceId"
            },
        )
        """

        resolved_config = self._get_resolved_config(self._erase_config, request_options)

        request_body = build_request_model(
            EraseWorkspaceRequest,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(EraseWorkspaceRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/EraseWorkspace",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            CommandReceipt,
            (
                None
                if response in (b"", "")
                else (
                    CommandReceipt.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CommandReceipt, response)
                )
            ),
        )

    @cast_models
    def invite_member(
        self,
        *,
        input: InviteMemberInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CommandReceipt:
        """
        Emails someone an invitation to join as an `owner`, `editor`, or `approver`.

        Parameters
        ----------
        input : InviteMemberInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CommandReceipt
            Command accepted and committed to the event log.

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.workspaces.invite_member(
            input={
                "email": "email",
                "invitation_id": "invitationId",
                "role": "owner",
                "workspace_id": "workspaceId"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._invite_member_config, request_options
        )

        request_body = build_request_model(
            InviteMemberRequest,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(InviteMemberRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/InviteMember",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            CommandReceipt,
            (
                None
                if response in (b"", "")
                else (
                    CommandReceipt.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CommandReceipt, response)
                )
            ),
        )

    @cast_models
    def issue_api_key(
        self,
        *,
        input: IssueApiKeyInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> IssueApiKeyResponse:
        """
        Creates an API key with the scopes you choose.

        Parameters
        ----------
        input : IssueApiKeyInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IssueApiKeyResponse
            Command accepted and committed to the event log.

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.workspaces.issue_api_key(
            input={
                "api_key_id": "apiKeyId",
                "digest": "digest",
                "label": "label",
                "prefix": "prefix",
                "scopes": [
                    "workspace:read"
                ],
                "workspace_id": "workspaceId"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._issue_api_key_config, request_options
        )

        request_body = build_request_model(
            IssueApiKeyRequest,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(IssueApiKeyRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/IssueApiKey",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            IssueApiKeyResponse,
            (
                None
                if response in (b"", "")
                else (
                    IssueApiKeyResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(IssueApiKeyResponse, response)
                )
            ),
        )

    @cast_models
    def remove_member(
        self,
        *,
        input: RemoveMemberInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CommandReceipt:
        """
        Removes someone from the workspace. The last owner can't be removed.

        Parameters
        ----------
        input : RemoveMemberInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CommandReceipt
            Command accepted and committed to the event log.

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.workspaces.remove_member(
            input={
                "user_id": "userId",
                "workspace_id": "workspaceId"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._remove_member_config, request_options
        )

        request_body = build_request_model(
            RemoveMemberRequest,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(RemoveMemberRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/RemoveMember",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            CommandReceipt,
            (
                None
                if response in (b"", "")
                else (
                    CommandReceipt.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CommandReceipt, response)
                )
            ),
        )

    @cast_models
    def rename(
        self,
        *,
        input: RenameWorkspaceInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CommandReceipt:
        """
        Changes the workspace's name and timezone.

        Parameters
        ----------
        input : RenameWorkspaceInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CommandReceipt
            Command accepted and committed to the event log.

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.workspaces.rename(
            input={
                "name": "name",
                "time_zone": "timeZone",
                "workspace_id": "workspaceId"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._rename_config, request_options
        )

        request_body = build_request_model(
            RenameWorkspaceRequest,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(RenameWorkspaceRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/RenameWorkspace",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            CommandReceipt,
            (
                None
                if response in (b"", "")
                else (
                    CommandReceipt.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CommandReceipt, response)
                )
            ),
        )

    @cast_models
    def revoke_api_key(
        self,
        *,
        input: RevokeApiKeyInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CommandReceipt:
        """
        Revokes an API key. It stops working right away.

        Parameters
        ----------
        input : RevokeApiKeyInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CommandReceipt
            Command accepted and committed to the event log.

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.workspaces.revoke_api_key(
            input={
                "api_key_id": "apiKeyId",
                "workspace_id": "workspaceId"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._revoke_api_key_config, request_options
        )

        request_body = build_request_model(
            RevokeApiKeyRequest,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(RevokeApiKeyRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/RevokeApiKey",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            CommandReceipt,
            (
                None
                if response in (b"", "")
                else (
                    CommandReceipt.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CommandReceipt, response)
                )
            ),
        )

    @cast_models
    def revoke_invitation(
        self,
        *,
        input: RevokeInvitationInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CommandReceipt:
        """
        Cancels an invitation that hasn't been accepted.

        Parameters
        ----------
        input : RevokeInvitationInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CommandReceipt
            Command accepted and committed to the event log.

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.workspaces.revoke_invitation(
            input={
                "invitation_id": "invitationId",
                "workspace_id": "workspaceId"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._revoke_invitation_config, request_options
        )

        request_body = build_request_model(
            RevokeInvitationRequest,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(RevokeInvitationRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/RevokeInvitation",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            CommandReceipt,
            (
                None
                if response in (b"", "")
                else (
                    CommandReceipt.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(CommandReceipt, response)
                )
            ),
        )

    @cast_models
    def get_keys(
        self,
        key: str,
        *,
        stream: Optional[str] = SENTINEL,
        version: Optional[int] = SENTINEL,
        sig: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> GetKeysWorkspacesResponse:
        """
        Lists API keys with their name, scopes, and status. It never returns the keys themselves.

        Parameters
        ----------
        key : str
            Your workspace's ID, such as `ws_northstar`.

        stream : typing.Optional[str]
            The `stream` from a write's receipt. Send it with `version` to be sure the result includes that write.

        version : typing.Optional[int]
            The `version` from a write's receipt.

        sig : typing.Optional[str]
            The `sig` from a write's receipt, if it has one.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetKeysWorkspacesResponse
            Success

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.workspaces.get_keys(
            key="key",
            stream="stream",
            version=2,
            sig="sig",
        )
        """

        Validator(str).validate(key, "key")
        Validator(str).is_optional().is_nullable().validate(stream, "stream")
        Validator(int).is_optional().is_nullable().validate(version, "version")
        Validator(str).is_optional().is_nullable().validate(sig, "sig")

        resolved_config = self._get_resolved_config(
            self._get_keys_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/WorkspaceKeys/{{key}}",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .add_path("key", key)
            .add_query("stream", stream)
            .add_query("version", version)
            .add_query("sig", sig)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            GetKeysWorkspacesResponse,
            (
                None
                if response in (b"", "")
                else (
                    GetKeysWorkspacesResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(GetKeysWorkspacesResponse, response)
                )
            ),
        )

    @cast_models
    def get_members(
        self,
        key: str,
        *,
        stream: Optional[str] = SENTINEL,
        version: Optional[int] = SENTINEL,
        sig: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> GetMembersWorkspacesResponse:
        """
        Lists members with their roles, and invitations that are still open.

        Parameters
        ----------
        key : str
            Your workspace's ID, such as `ws_northstar`.

        stream : typing.Optional[str]
            The `stream` from a write's receipt. Send it with `version` to be sure the result includes that write.

        version : typing.Optional[int]
            The `version` from a write's receipt.

        sig : typing.Optional[str]
            The `sig` from a write's receipt, if it has one.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetMembersWorkspacesResponse
            Success

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.workspaces.get_members(
            key="key",
            stream="stream",
            version=3,
            sig="sig",
        )
        """

        Validator(str).validate(key, "key")
        Validator(str).is_optional().is_nullable().validate(stream, "stream")
        Validator(int).is_optional().is_nullable().validate(version, "version")
        Validator(str).is_optional().is_nullable().validate(sig, "sig")

        resolved_config = self._get_resolved_config(
            self._get_members_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/WorkspaceMembers/{{key}}",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .add_path("key", key)
            .add_query("stream", stream)
            .add_query("version", version)
            .add_query("sig", sig)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            GetMembersWorkspacesResponse,
            (
                None
                if response in (b"", "")
                else (
                    GetMembersWorkspacesResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(GetMembersWorkspacesResponse, response)
                )
            ),
        )


class RawWorkspacesClient:
    """
    Raw-response client for WorkspacesClient.

    Each method delegates to the matching :class:`WorkspacesClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: WorkspacesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def accept_invitation(
        self,
        *,
        input: AcceptInvitationInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Union[ConsistencyMode, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = WorkspacesClient.accept_invitation(
            self._client,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def change_member_role(
        self,
        *,
        input: ChangeMemberRoleInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = WorkspacesClient.change_member_role(
            self._client,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def create(
        self,
        *,
        input: CreateWorkspaceInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateWorkspaceResponse]:
        data = WorkspacesClient.create(
            self._client,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def erase(
        self,
        *,
        input: EraseWorkspaceInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = WorkspacesClient.erase(
            self._client,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def invite_member(
        self,
        *,
        input: InviteMemberInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = WorkspacesClient.invite_member(
            self._client,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def issue_api_key(
        self,
        *,
        input: IssueApiKeyInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[IssueApiKeyResponse]:
        data = WorkspacesClient.issue_api_key(
            self._client,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def remove_member(
        self,
        *,
        input: RemoveMemberInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = WorkspacesClient.remove_member(
            self._client,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def rename(
        self,
        *,
        input: RenameWorkspaceInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = WorkspacesClient.rename(
            self._client,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def revoke_api_key(
        self,
        *,
        input: RevokeApiKeyInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = WorkspacesClient.revoke_api_key(
            self._client,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def revoke_invitation(
        self,
        *,
        input: RevokeInvitationInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = WorkspacesClient.revoke_invitation(
            self._client,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get_keys(
        self,
        key: str,
        *,
        stream: Optional[str] = SENTINEL,
        version: Optional[int] = SENTINEL,
        sig: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetKeysWorkspacesResponse]:
        data = WorkspacesClient.get_keys(
            self._client,
            key,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "stream": stream,
                        "version": version,
                        "sig": sig,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get_members(
        self,
        key: str,
        *,
        stream: Optional[str] = SENTINEL,
        version: Optional[int] = SENTINEL,
        sig: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetMembersWorkspacesResponse]:
        data = WorkspacesClient.get_members(
            self._client,
            key,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "stream": stream,
                        "version": version,
                        "sig": sig,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncWorkspacesClient(WorkspacesClient):
    """
    Async wrapper for WorkspacesClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawWorkspacesClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawWorkspacesClient(self)

    def accept_invitation(  # type: ignore[override]
        self,
        *,
        input: AcceptInvitationInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Union[ConsistencyMode, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CommandReceipt]:
        """
        Adds the signed-in person to the workspace that invited them.

        Parameters
        ----------
        input : AcceptInvitationInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CommandReceipt
            Command accepted and committed to the event log.

        Examples
        --------
        import asyncio

        from peal_social import AsyncPeal
        from peal_social.environment import PealEnvironment

        client = AsyncPeal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.workspaces.accept_invitation(
                input={
                    "email": "email",
                    "invitation_id": "invitationId",
                    "user_id": "userId",
                    "workspace_id": "workspaceId"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().accept_invitation)(
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def change_member_role(  # type: ignore[override]
        self,
        *,
        input: ChangeMemberRoleInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CommandReceipt]:
        """
        Makes a member an `owner`, `editor`, or `approver`. A workspace always keeps at least one owner.

        Parameters
        ----------
        input : ChangeMemberRoleInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CommandReceipt
            Command accepted and committed to the event log.

        Examples
        --------
        import asyncio

        from peal_social import AsyncPeal
        from peal_social.environment import PealEnvironment

        client = AsyncPeal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.workspaces.change_member_role(
                input={
                    "role": "owner",
                    "user_id": "userId",
                    "workspace_id": "workspaceId"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().change_member_role)(
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def create(  # type: ignore[override]
        self,
        *,
        input: CreateWorkspaceInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CreateWorkspaceResponse]:
        """
        Creates a workspace owned by the signed-in person.

        Parameters
        ----------
        input : CreateWorkspaceInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateWorkspaceResponse
            Command accepted and committed to the event log.

        Examples
        --------
        import asyncio

        from peal_social import AsyncPeal
        from peal_social.environment import PealEnvironment

        client = AsyncPeal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.workspaces.create(
                input={
                    "name": "name",
                    "owner_id": "ownerId",
                    "slug": "slug",
                    "time_zone": "timeZone",
                    "workspace_id": "workspaceId"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().create)(
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def erase(  # type: ignore[override]
        self,
        *,
        input: EraseWorkspaceInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CommandReceipt]:
        """
        Permanently deletes the workspace with its posts, media, analytics, and account access. It can't be undone.

        Parameters
        ----------
        input : EraseWorkspaceInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CommandReceipt
            Command accepted and committed to the event log.

        Examples
        --------
        import asyncio

        from peal_social import AsyncPeal
        from peal_social.environment import PealEnvironment

        client = AsyncPeal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.workspaces.erase(
                input={
                    "workspace_id": "workspaceId"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().erase)(
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def invite_member(  # type: ignore[override]
        self,
        *,
        input: InviteMemberInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CommandReceipt]:
        """
        Emails someone an invitation to join as an `owner`, `editor`, or `approver`.

        Parameters
        ----------
        input : InviteMemberInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CommandReceipt
            Command accepted and committed to the event log.

        Examples
        --------
        import asyncio

        from peal_social import AsyncPeal
        from peal_social.environment import PealEnvironment

        client = AsyncPeal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.workspaces.invite_member(
                input={
                    "email": "email",
                    "invitation_id": "invitationId",
                    "role": "owner",
                    "workspace_id": "workspaceId"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().invite_member)(
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def issue_api_key(  # type: ignore[override]
        self,
        *,
        input: IssueApiKeyInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[IssueApiKeyResponse]:
        """
        Creates an API key with the scopes you choose.

        Parameters
        ----------
        input : IssueApiKeyInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IssueApiKeyResponse
            Command accepted and committed to the event log.

        Examples
        --------
        import asyncio

        from peal_social import AsyncPeal
        from peal_social.environment import PealEnvironment

        client = AsyncPeal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.workspaces.issue_api_key(
                input={
                    "api_key_id": "apiKeyId",
                    "digest": "digest",
                    "label": "label",
                    "prefix": "prefix",
                    "scopes": [
                        "workspace:read"
                    ],
                    "workspace_id": "workspaceId"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().issue_api_key)(
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def remove_member(  # type: ignore[override]
        self,
        *,
        input: RemoveMemberInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CommandReceipt]:
        """
        Removes someone from the workspace. The last owner can't be removed.

        Parameters
        ----------
        input : RemoveMemberInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CommandReceipt
            Command accepted and committed to the event log.

        Examples
        --------
        import asyncio

        from peal_social import AsyncPeal
        from peal_social.environment import PealEnvironment

        client = AsyncPeal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.workspaces.remove_member(
                input={
                    "user_id": "userId",
                    "workspace_id": "workspaceId"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().remove_member)(
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def rename(  # type: ignore[override]
        self,
        *,
        input: RenameWorkspaceInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CommandReceipt]:
        """
        Changes the workspace's name and timezone.

        Parameters
        ----------
        input : RenameWorkspaceInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CommandReceipt
            Command accepted and committed to the event log.

        Examples
        --------
        import asyncio

        from peal_social import AsyncPeal
        from peal_social.environment import PealEnvironment

        client = AsyncPeal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.workspaces.rename(
                input={
                    "name": "name",
                    "time_zone": "timeZone",
                    "workspace_id": "workspaceId"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().rename)(
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def revoke_api_key(  # type: ignore[override]
        self,
        *,
        input: RevokeApiKeyInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CommandReceipt]:
        """
        Revokes an API key. It stops working right away.

        Parameters
        ----------
        input : RevokeApiKeyInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CommandReceipt
            Command accepted and committed to the event log.

        Examples
        --------
        import asyncio

        from peal_social import AsyncPeal
        from peal_social.environment import PealEnvironment

        client = AsyncPeal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.workspaces.revoke_api_key(
                input={
                    "api_key_id": "apiKeyId",
                    "workspace_id": "workspaceId"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().revoke_api_key)(
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def revoke_invitation(  # type: ignore[override]
        self,
        *,
        input: RevokeInvitationInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CommandReceipt]:
        """
        Cancels an invitation that hasn't been accepted.

        Parameters
        ----------
        input : RevokeInvitationInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CommandReceipt
            Command accepted and committed to the event log.

        Examples
        --------
        import asyncio

        from peal_social import AsyncPeal
        from peal_social.environment import PealEnvironment

        client = AsyncPeal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.workspaces.revoke_invitation(
                input={
                    "invitation_id": "invitationId",
                    "workspace_id": "workspaceId"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().revoke_invitation)(
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get_keys(  # type: ignore[override]
        self,
        key: str,
        *,
        stream: Optional[str] = SENTINEL,
        version: Optional[int] = SENTINEL,
        sig: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[GetKeysWorkspacesResponse]:
        """
        Lists API keys with their name, scopes, and status. It never returns the keys themselves.

        Parameters
        ----------
        key : str
            Your workspace's ID, such as `ws_northstar`.

        stream : typing.Optional[str]
            The `stream` from a write's receipt. Send it with `version` to be sure the result includes that write.

        version : typing.Optional[int]
            The `version` from a write's receipt.

        sig : typing.Optional[str]
            The `sig` from a write's receipt, if it has one.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetKeysWorkspacesResponse
            Success

        Examples
        --------
        import asyncio

        from peal_social import AsyncPeal
        from peal_social.environment import PealEnvironment

        client = AsyncPeal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.workspaces.get_keys(
                key="key",
                stream="stream",
                version=2,
                sig="sig",
            )


        asyncio.run(main())
        """
        return to_async(super().get_keys)(
            key,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "stream": stream,
                        "version": version,
                        "sig": sig,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get_members(  # type: ignore[override]
        self,
        key: str,
        *,
        stream: Optional[str] = SENTINEL,
        version: Optional[int] = SENTINEL,
        sig: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[GetMembersWorkspacesResponse]:
        """
        Lists members with their roles, and invitations that are still open.

        Parameters
        ----------
        key : str
            Your workspace's ID, such as `ws_northstar`.

        stream : typing.Optional[str]
            The `stream` from a write's receipt. Send it with `version` to be sure the result includes that write.

        version : typing.Optional[int]
            The `version` from a write's receipt.

        sig : typing.Optional[str]
            The `sig` from a write's receipt, if it has one.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetMembersWorkspacesResponse
            Success

        Examples
        --------
        import asyncio

        from peal_social import AsyncPeal
        from peal_social.environment import PealEnvironment

        client = AsyncPeal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )


        async def main() -> None:
            await client.workspaces.get_members(
                key="key",
                stream="stream",
                version=3,
                sig="sig",
            )


        asyncio.run(main())
        """
        return to_async(super().get_members)(
            key,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "stream": stream,
                        "version": version,
                        "sig": sig,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )


class AsyncRawWorkspacesClient:
    """
    Async raw-response client for AsyncWorkspacesClient.
    """

    def __init__(self, client: AsyncWorkspacesClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def accept_invitation(
        self,
        *,
        input: AcceptInvitationInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Union[ConsistencyMode, None] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = await AsyncWorkspacesClient.accept_invitation(
            self._client,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def change_member_role(
        self,
        *,
        input: ChangeMemberRoleInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = await AsyncWorkspacesClient.change_member_role(
            self._client,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def create(
        self,
        *,
        input: CreateWorkspaceInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateWorkspaceResponse]:
        data = await AsyncWorkspacesClient.create(
            self._client,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def erase(
        self,
        *,
        input: EraseWorkspaceInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = await AsyncWorkspacesClient.erase(
            self._client,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def invite_member(
        self,
        *,
        input: InviteMemberInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = await AsyncWorkspacesClient.invite_member(
            self._client,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def issue_api_key(
        self,
        *,
        input: IssueApiKeyInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[IssueApiKeyResponse]:
        data = await AsyncWorkspacesClient.issue_api_key(
            self._client,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def remove_member(
        self,
        *,
        input: RemoveMemberInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = await AsyncWorkspacesClient.remove_member(
            self._client,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def rename(
        self,
        *,
        input: RenameWorkspaceInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = await AsyncWorkspacesClient.rename(
            self._client,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def revoke_api_key(
        self,
        *,
        input: RevokeApiKeyInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = await AsyncWorkspacesClient.revoke_api_key(
            self._client,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def revoke_invitation(
        self,
        *,
        input: RevokeInvitationInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = await AsyncWorkspacesClient.revoke_invitation(
            self._client,
            input=input,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "command_id": command_id,
                        "consistency": consistency,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get_keys(
        self,
        key: str,
        *,
        stream: Optional[str] = SENTINEL,
        version: Optional[int] = SENTINEL,
        sig: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetKeysWorkspacesResponse]:
        data = await AsyncWorkspacesClient.get_keys(
            self._client,
            key,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "stream": stream,
                        "version": version,
                        "sig": sig,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get_members(
        self,
        key: str,
        *,
        stream: Optional[str] = SENTINEL,
        version: Optional[int] = SENTINEL,
        sig: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetMembersWorkspacesResponse]:
        data = await AsyncWorkspacesClient.get_members(
            self._client,
            key,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "stream": stream,
                        "version": version,
                        "sig": sig,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
