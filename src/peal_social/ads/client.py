from typing import Any, Optional, cast as _typing_cast, Generator, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types.utils.base_model import build_request_model
from ..types.rollback_change_unprocessable_entity_response import (
    RollbackChangeUnprocessableEntityResponse_adapter,
)
from ..types.rollback_change_forbidden_response import (
    RollbackChangeForbiddenResponse_adapter,
)
from ..types.reject_change_unprocessable_entity_response import (
    RejectChangeUnprocessableEntityResponse_adapter,
)
from ..types.reject_change_forbidden_response import (
    RejectChangeForbiddenResponse_adapter,
)
from ..types.propose_change_unprocessable_entity_response import (
    ProposeChangeUnprocessableEntityResponse_adapter,
)
from ..types.disconnect_account_unprocessable_entity_response import (
    DisconnectAccountUnprocessableEntityResponse_adapter,
)
from ..types.disconnect_account_forbidden_response import (
    DisconnectAccountForbiddenResponse_adapter,
)
from ..types.connect_account_unprocessable_entity_response import (
    ConnectAccountUnprocessableEntityResponse_adapter,
)
from ..types.configure_writes_unprocessable_entity_response import (
    ConfigureWritesUnprocessableEntityResponse_adapter,
)
from ..types.configure_writes_forbidden_response import (
    ConfigureWritesForbiddenResponse_adapter,
)
from ..types.approve_change_unprocessable_entity_response import (
    ApproveChangeUnprocessableEntityResponse_adapter,
)
from ..types.approve_change_forbidden_response import (
    ApproveChangeForbiddenResponse_adapter,
)
from ..types import (
    AdChangeKind,
    AdNetwork,
    ApiBadRequestErrorEncoded,
    ApiConflictErrorEncoded,
    ApiForbiddenErrorEncoded,
    ApiNotFoundErrorEncoded,
    ApiServiceUnavailableErrorEncoded,
    ApiUnauthorizedErrorEncoded,
    ApproveAdChangeRequest,
    ApproveChangeForbiddenResponse,
    ApproveChangeUnprocessableEntityResponse,
    CommandReceipt,
    ConfigureAdAccountWritesRequest,
    ConfigureWritesForbiddenResponse,
    ConfigureWritesUnprocessableEntityResponse,
    ConnectAccountUnprocessableEntityResponse,
    ConnectAdAccountRequest,
    ConnectAdAccountResponse,
    ConsistencyMode,
    ConsistencyTimeoutEncoded,
    DisconnectAccountForbiddenResponse,
    DisconnectAccountUnprocessableEntityResponse,
    DisconnectAdAccountRequest,
    ForbiddenEncoded,
    GetAdsResponse,
    GetChangeSheetAdsResponse,
    NotSignedInEncoded,
    ProposeAdChangeRequest,
    ProposeAdChangeResponse,
    ProposeChangeSheetAdsResponse,
    ProposeChangeSheetRequest,
    ProposeChangeUnprocessableEntityResponse,
    RejectAdChangeRequest,
    RejectChangeForbiddenResponse,
    RejectChangeUnprocessableEntityResponse,
    RollbackAdChangeRequest,
    RollbackChangeForbiddenResponse,
    RollbackChangeUnprocessableEntityResponse,
    WatchAdsResponse,
)
from ..requests.rollback_ad_change_input_params import RollbackAdChangeInputParams
from ..requests.reject_ad_change_input_params import RejectAdChangeInputParams
from ..requests.propose_ad_change_input_params import ProposeAdChangeInputParams
from ..requests.disconnect_ad_account_input_params import DisconnectAdAccountInputParams
from ..requests.connect_ad_account_input_params import ConnectAdAccountInputParams
from ..requests.configure_ad_account_writes_input_params import (
    ConfigureAdAccountWritesInputParams,
)
from ..requests.approve_ad_change_input_params import ApproveAdChangeInputParams
from ..net.transport.stream import Stream, iter_stream_events
from ..net.transport.serializer import Serializer
from ..net.transport.response import deserialize_sse_event
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import PealEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable, AsyncGenerator
from ..net.transport.stream import AsyncStream
import asyncio
import threading


class AdsClient(BaseService):
    """
    Fern-style resource client for AdsClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._propose_change_sheet_config: SdkConfig = {}
        self._get_change_sheet_config: SdkConfig = {}
        self._approve_change_config: SdkConfig = {}
        self._configure_writes_config: SdkConfig = {}
        self._connect_account_config: SdkConfig = {}
        self._disconnect_account_config: SdkConfig = {}
        self._propose_change_config: SdkConfig = {}
        self._reject_change_config: SdkConfig = {}
        self._rollback_change_config: SdkConfig = {}
        self._get_config: SdkConfig = {}
        self._watch_config: SdkConfig = {}

    def set_propose_change_sheet_config(self, config: SdkConfig):
        """
        Sets method-level configuration for propose_change_sheet.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._propose_change_sheet_config = config
        return self

    def set_get_change_sheet_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get_change_sheet.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_change_sheet_config = config
        return self

    def set_approve_change_config(self, config: SdkConfig):
        """
        Sets method-level configuration for approve_change.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._approve_change_config = config
        return self

    def set_configure_writes_config(self, config: SdkConfig):
        """
        Sets method-level configuration for configure_writes.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._configure_writes_config = config
        return self

    def set_connect_account_config(self, config: SdkConfig):
        """
        Sets method-level configuration for connect_account.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._connect_account_config = config
        return self

    def set_disconnect_account_config(self, config: SdkConfig):
        """
        Sets method-level configuration for disconnect_account.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._disconnect_account_config = config
        return self

    def set_propose_change_config(self, config: SdkConfig):
        """
        Sets method-level configuration for propose_change.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._propose_change_config = config
        return self

    def set_reject_change_config(self, config: SdkConfig):
        """
        Sets method-level configuration for reject_change.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._reject_change_config = config
        return self

    def set_rollback_change_config(self, config: SdkConfig):
        """
        Sets method-level configuration for rollback_change.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._rollback_change_config = config
        return self

    def set_get_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_config = config
        return self

    def set_watch_config(self, config: SdkConfig):
        """
        Sets method-level configuration for watch.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._watch_config = config
        return self

    @property
    def with_raw_response(self) -> "RawAdsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawAdsClient(self)

    @cast_models
    def propose_change_sheet(
        self,
        *,
        ad_account_id: str,
        currency: str,
        current_value: str,
        field: str,
        kind: AdChangeKind,
        network: AdNetwork,
        proposed_value: str,
        rationale: str,
        target_ref: str,
        current_daily_budget_minor_units: Optional[int] = SENTINEL,
        proposed_daily_budget_minor_units: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ProposeChangeSheetAdsResponse:
        """
        Proposes an ad change that waits for an owner's approval. A budget change of more than 50% is refused by default, and more than 20% adds a warning.

        Parameters
        ----------
        ad_account_id : str

        currency : str
            ISO-4217 3-letter currency code for connected external ad accounts.

        current_value : str

        field : str

        kind : AdChangeKind
            Type of ad change proposed in the human-approved Change Sheet.

        network : AdNetwork
            The ad network.

        proposed_value : str

        rationale : str

        target_ref : str

        current_daily_budget_minor_units : typing.Optional[int]

        proposed_daily_budget_minor_units : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProposeChangeSheetAdsResponse
            Success

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.ads.propose_change_sheet(
            ad_account_id="adAccountId",
            currency="ad ex",
            current_value="currentValue",
            field="field",
            kind="pauseCampaign",
            network="meta",
            proposed_value="proposedValue",
            rationale="rationale",
            target_ref="targetRef",
        )
        """

        resolved_config = self._get_resolved_config(
            self._propose_change_sheet_config, request_options
        )

        request_body = build_request_model(
            ProposeChangeSheetRequest,
            ad_account_id=ad_account_id,
            currency=currency,
            current_value=current_value,
            field=field,
            kind=kind,
            network=network,
            proposed_value=proposed_value,
            rationale=rationale,
            target_ref=target_ref,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "current_daily_budget_minor_units": current_daily_budget_minor_units,
                        "proposed_daily_budget_minor_units": proposed_daily_budget_minor_units,
                    }.items()
                    if v is not SENTINEL
                }
            ),
        )
        Validator(ProposeChangeSheetRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/ads/change-sheets",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .add_error(400, ApiBadRequestErrorEncoded)
            .add_error(404, ApiNotFoundErrorEncoded)
            .add_error(409, ApiConflictErrorEncoded)
            .add_error(503, ApiServiceUnavailableErrorEncoded)
            .serialize()
            .set_method("POST")
            .set_body(request_body)
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            ProposeChangeSheetAdsResponse,
            (
                None
                if response in (b"", "")
                else (
                    ProposeChangeSheetAdsResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ProposeChangeSheetAdsResponse, response)
                )
            ),
        )

    @cast_models
    def get_change_sheet(
        self, change_sheet_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> GetChangeSheetAdsResponse:
        """
        Returns a proposed ad change and its status.

        Parameters
        ----------
        change_sheet_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetChangeSheetAdsResponse
            Success

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.ads.get_change_sheet(
            change_sheet_id="changeSheetId",
        )
        """

        Validator(str).validate(change_sheet_id, "change_sheet_id")

        resolved_config = self._get_resolved_config(
            self._get_change_sheet_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/ads/change-sheets/{{changeSheetId}}",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .add_path("changeSheetId", change_sheet_id)
            .add_error(400, ApiBadRequestErrorEncoded)
            .add_error(404, ApiNotFoundErrorEncoded)
            .add_error(409, ApiConflictErrorEncoded)
            .add_error(503, ApiServiceUnavailableErrorEncoded)
            .serialize()
            .set_method("GET")
        )

        response, status, _ = self.send_request(serialized_request)
        return _typing_cast(
            GetChangeSheetAdsResponse,
            (
                None
                if response in (b"", "")
                else (
                    GetChangeSheetAdsResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(GetChangeSheetAdsResponse, response)
                )
            ),
        )

    @cast_models
    def approve_change(
        self,
        *,
        input: ApproveAdChangeInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CommandReceipt:
        """
        Approves a proposed ad change. Peal checks it against the account's limits, applies it, and confirms it on the ad network.

        Parameters
        ----------
        input : ApproveAdChangeInput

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
        client.ads.approve_change(
            command_id="cmd_approve_prop_meta_01",
            consistency="strong",
            input={
                "ad_account_id": "ad_meta_northstar",
                "proposal_id": "prop_meta_01",
                "remaining_days_in_month": 15,
                "workspace_id": "ws_northstar"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._approve_change_config, request_options
        )

        request_body = build_request_model(
            ApproveAdChangeRequest,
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
        Validator(ApproveAdChangeRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/ApproveAdChange",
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
    def configure_writes(
        self,
        *,
        input: ConfigureAdAccountWritesInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CommandReceipt:
        """
        Allows or blocks approved changes on an ad account, and sets its daily cap and monthly ceiling.

        Parameters
        ----------
        input : ConfigureAdAccountWritesInput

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
        client.ads.configure_writes(
            input={
                "ad_account_id": "adAccountId",
                "daily_budget_cap_cents": 7650149178169709,
                "enable_writes": False,
                "monthly_spend_ceiling_cents": 7715874034110697,
                "workspace_id": "workspaceId"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._configure_writes_config, request_options
        )

        request_body = build_request_model(
            ConfigureAdAccountWritesRequest,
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
        Validator(ConfigureAdAccountWritesRequest).validate(
            request_body, "request_body"
        )
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/ConfigureAdAccountWrites",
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
    def connect_account(
        self,
        *,
        input: ConnectAdAccountInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ConnectAdAccountResponse:
        """
        Adds an ad account, which starts as read-only. The Peal app calls this for you after sign-in on the ad network.

        Parameters
        ----------
        input : ConnectAdAccountInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConnectAdAccountResponse
            Command accepted and committed to the event log.

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.ads.connect_account(
            input={
                "ad_account_id": "adAccountId",
                "default_attribution_window": "1d_view_7d_click",
                "display_name": "displayName",
                "external_account_id": "externalAccountId",
                "network": "meta",
                "vault_ref": "vaultRef",
                "workspace_id": "workspaceId"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._connect_account_config, request_options
        )

        request_body = build_request_model(
            ConnectAdAccountRequest,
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
        Validator(ConnectAdAccountRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/ConnectAdAccount",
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
            ConnectAdAccountResponse,
            (
                None
                if response in (b"", "")
                else (
                    ConnectAdAccountResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ConnectAdAccountResponse, response)
                )
            ),
        )

    @cast_models
    def disconnect_account(
        self,
        *,
        input: DisconnectAdAccountInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CommandReceipt:
        """
        Disconnects an ad account and deletes its stored access.

        Parameters
        ----------
        input : DisconnectAdAccountInput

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
        client.ads.disconnect_account(
            input={
                "ad_account_id": "adAccountId",
                "workspace_id": "workspaceId"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._disconnect_account_config, request_options
        )

        request_body = build_request_model(
            DisconnectAdAccountRequest,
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
        Validator(DisconnectAdAccountRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/DisconnectAdAccount",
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
    def propose_change(
        self,
        *,
        input: ProposeAdChangeInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> ProposeAdChangeResponse:
        """
        Creates a Change Sheet that waits for an owner's approval. Nothing changes on the ad network until then.

        Parameters
        ----------
        input : ProposeAdChangeInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProposeAdChangeResponse
            Command accepted and committed to the event log.

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.ads.propose_change(
            command_id="cmd_propose_meta_01",
            input={
                "ad_account_id": "ad_meta_northstar",
                "campaign_id": "cmp_meta_retarg",
                "current_value": "$100/day",
                "estimated_daily_spend_delta_cents": 2000,
                "field": "dailyBudgetUsd",
                "kind": "updateBudget",
                "linked_post_id": "linkedPostId",
                "network": "meta",
                "proposal_id": "prop_meta_01",
                "proposed_daily_budget_cents": 12000,
                "proposed_value": "$120/day",
                "rationale": "Return on ad spend reached 3.8x over the last seven days.",
                "target_ref": "adset_q4_retarg",
                "workspace_id": "ws_northstar"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._propose_change_config, request_options
        )

        request_body = build_request_model(
            ProposeAdChangeRequest,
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
        Validator(ProposeAdChangeRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/ProposeAdChange",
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
            ProposeAdChangeResponse,
            (
                None
                if response in (b"", "")
                else (
                    ProposeAdChangeResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(ProposeAdChangeResponse, response)
                )
            ),
        )

    @cast_models
    def reject_change(
        self,
        *,
        input: RejectAdChangeInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CommandReceipt:
        """
        Rejects a proposed ad change, with a reason.

        Parameters
        ----------
        input : RejectAdChangeInput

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
        client.ads.reject_change(
            input={
                "proposal_id": "proposalId",
                "reason": "reason",
                "workspace_id": "workspaceId"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._reject_change_config, request_options
        )

        request_body = build_request_model(
            RejectAdChangeRequest,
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
        Validator(RejectAdChangeRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/RejectAdChange",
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
    def rollback_change(
        self,
        *,
        input: RollbackAdChangeInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> CommandReceipt:
        """
        Restores the value from before a verified change.

        Parameters
        ----------
        input : RollbackAdChangeInput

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
        client.ads.rollback_change(
            command_id="cmd_rollback_prop_meta_01",
            consistency="strong",
            input={
                "proposal_id": "prop_meta_01",
                "workspace_id": "ws_northstar"
            },
        )
        """

        resolved_config = self._get_resolved_config(
            self._rollback_change_config, request_options
        )

        request_body = build_request_model(
            RollbackAdChangeRequest,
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
        Validator(RollbackAdChangeRequest).validate(request_body, "request_body")
        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/RollbackAdChange",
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
    def get(
        self,
        key: str,
        *,
        stream: Optional[str] = SENTINEL,
        version: Optional[int] = SENTINEL,
        sig: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> GetAdsResponse:
        """
        Returns connected ad accounts, campaigns, and proposed changes.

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
        GetAdsResponse
            Success

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        client.ads.get(
            key="key",
            stream="stream",
            version=4,
            sig="sig",
        )
        """

        Validator(str).validate(key, "key")
        Validator(str).is_optional().is_nullable().validate(stream, "stream")
        Validator(int).is_optional().is_nullable().validate(version, "version")
        Validator(str).is_optional().is_nullable().validate(sig, "sig")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/WorkspaceAds/{{key}}",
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
            GetAdsResponse,
            (
                None
                if response in (b"", "")
                else (
                    GetAdsResponse.model_validate(response)
                    if should_validate_response(resolved_config)
                    else construct_lenient(GetAdsResponse, response)
                )
            ),
        )

    @cast_models
    def watch(
        self, key: str, *, request_options: Optional[RequestOptions] = None
    ) -> Stream[WatchAdsResponse]:
        """
        Sends the current ad accounts and proposed changes, then again whenever something changes.

        Parameters
        ----------
        key : str
            Your workspace's ID, such as `ws_northstar`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Stream[WatchAdsResponse]
            Success

        Examples
        --------
        from peal_social import Peal
        from peal_social.environment import PealEnvironment

        client = Peal(
            token="YOUR_TOKEN",
            environment=PealEnvironment.PRODUCTION,
        )
        response = client.ads.watch(
            key="key",
        )
        for chunk in response:
            print(chunk)
        """

        Validator(str).validate(key, "key")

        resolved_config = self._get_resolved_config(self._watch_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or PealEnvironment.DEFAULT.url}/v1/WorkspaceAds/{{key}}/watch",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "X-PostHog-Session-Id", self._global_headers.get("X-PostHog-Session-Id")
            )
            .add_header("Accept", "text/event-stream")
            .add_path("key", key)
            .serialize()
            .set_method("GET")
        )

        def _frames():
            for response, status, content in self.stream_request(serialized_request):
                yield (
                    response,
                    (
                        deserialize_sse_event(WatchAdsResponse.model_validate, response)
                        if should_validate_response(resolved_config)
                        else deserialize_sse_event(
                            lambda payload: construct_lenient(
                                WatchAdsResponse, payload
                            ),
                            response,
                        )
                    ),
                )

        return Stream(events=lambda: iter_stream_events(_frames(), sse=True))


class RawAdsClient:
    """
    Raw-response client for AdsClient.

    Each method delegates to the matching :class:`AdsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: AdsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def propose_change_sheet(
        self,
        *,
        ad_account_id: str,
        currency: str,
        current_value: str,
        field: str,
        kind: AdChangeKind,
        network: AdNetwork,
        proposed_value: str,
        rationale: str,
        target_ref: str,
        current_daily_budget_minor_units: Optional[int] = SENTINEL,
        proposed_daily_budget_minor_units: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ProposeChangeSheetAdsResponse]:
        data = AdsClient.propose_change_sheet(
            self._client,
            ad_account_id=ad_account_id,
            currency=currency,
            current_value=current_value,
            field=field,
            kind=kind,
            network=network,
            proposed_value=proposed_value,
            rationale=rationale,
            target_ref=target_ref,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "current_daily_budget_minor_units": current_daily_budget_minor_units,
                        "proposed_daily_budget_minor_units": proposed_daily_budget_minor_units,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def get_change_sheet(
        self, change_sheet_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[GetChangeSheetAdsResponse]:
        data = AdsClient.get_change_sheet(
            self._client, change_sheet_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def approve_change(
        self,
        *,
        input: ApproveAdChangeInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = AdsClient.approve_change(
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

    def configure_writes(
        self,
        *,
        input: ConfigureAdAccountWritesInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = AdsClient.configure_writes(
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

    def connect_account(
        self,
        *,
        input: ConnectAdAccountInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ConnectAdAccountResponse]:
        data = AdsClient.connect_account(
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

    def disconnect_account(
        self,
        *,
        input: DisconnectAdAccountInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = AdsClient.disconnect_account(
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

    def propose_change(
        self,
        *,
        input: ProposeAdChangeInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ProposeAdChangeResponse]:
        data = AdsClient.propose_change(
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

    def reject_change(
        self,
        *,
        input: RejectAdChangeInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = AdsClient.reject_change(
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

    def rollback_change(
        self,
        *,
        input: RollbackAdChangeInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = AdsClient.rollback_change(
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

    def get(
        self,
        key: str,
        *,
        stream: Optional[str] = SENTINEL,
        version: Optional[int] = SENTINEL,
        sig: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetAdsResponse]:
        data = AdsClient.get(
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

    def watch(
        self, key: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[Stream[WatchAdsResponse]]:
        _call_client = self._client._for_one_call()
        data = AdsClient.watch(_call_client, key, request_options=request_options)
        return HttpResponse(
            data=data, response_source=lambda: _call_client._last_response
        )


class AsyncAdsClient(AdsClient):
    """
    Async wrapper for AdsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawAdsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawAdsClient(self)

    def propose_change_sheet(  # type: ignore[override]
        self,
        *,
        ad_account_id: str,
        currency: str,
        current_value: str,
        field: str,
        kind: AdChangeKind,
        network: AdNetwork,
        proposed_value: str,
        rationale: str,
        target_ref: str,
        current_daily_budget_minor_units: Optional[int] = SENTINEL,
        proposed_daily_budget_minor_units: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ProposeChangeSheetAdsResponse]:
        """
        Proposes an ad change that waits for an owner's approval. A budget change of more than 50% is refused by default, and more than 20% adds a warning.

        Parameters
        ----------
        ad_account_id : str

        currency : str
            ISO-4217 3-letter currency code for connected external ad accounts.

        current_value : str

        field : str

        kind : AdChangeKind
            Type of ad change proposed in the human-approved Change Sheet.

        network : AdNetwork
            The ad network.

        proposed_value : str

        rationale : str

        target_ref : str

        current_daily_budget_minor_units : typing.Optional[int]

        proposed_daily_budget_minor_units : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProposeChangeSheetAdsResponse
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
            await client.ads.propose_change_sheet(
                ad_account_id="adAccountId",
                currency="ad ex",
                current_value="currentValue",
                field="field",
                kind="pauseCampaign",
                network="meta",
                proposed_value="proposedValue",
                rationale="rationale",
                target_ref="targetRef",
            )


        asyncio.run(main())
        """
        return to_async(super().propose_change_sheet)(
            ad_account_id=ad_account_id,
            currency=currency,
            current_value=current_value,
            field=field,
            kind=kind,
            network=network,
            proposed_value=proposed_value,
            rationale=rationale,
            target_ref=target_ref,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "current_daily_budget_minor_units": current_daily_budget_minor_units,
                        "proposed_daily_budget_minor_units": proposed_daily_budget_minor_units,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def get_change_sheet(  # type: ignore[override]
        self, change_sheet_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> Awaitable[GetChangeSheetAdsResponse]:
        """
        Returns a proposed ad change and its status.

        Parameters
        ----------
        change_sheet_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetChangeSheetAdsResponse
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
            await client.ads.get_change_sheet(
                change_sheet_id="changeSheetId",
            )


        asyncio.run(main())
        """
        return to_async(super().get_change_sheet)(
            change_sheet_id, request_options=request_options
        )

    def approve_change(  # type: ignore[override]
        self,
        *,
        input: ApproveAdChangeInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CommandReceipt]:
        """
        Approves a proposed ad change. Peal checks it against the account's limits, applies it, and confirms it on the ad network.

        Parameters
        ----------
        input : ApproveAdChangeInput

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
            await client.ads.approve_change(
                command_id="cmd_approve_prop_meta_01",
                consistency="strong",
                input={
                    "ad_account_id": "ad_meta_northstar",
                    "proposal_id": "prop_meta_01",
                    "remaining_days_in_month": 15,
                    "workspace_id": "ws_northstar"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().approve_change)(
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

    def configure_writes(  # type: ignore[override]
        self,
        *,
        input: ConfigureAdAccountWritesInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CommandReceipt]:
        """
        Allows or blocks approved changes on an ad account, and sets its daily cap and monthly ceiling.

        Parameters
        ----------
        input : ConfigureAdAccountWritesInput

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
            await client.ads.configure_writes(
                input={
                    "ad_account_id": "adAccountId",
                    "daily_budget_cap_cents": 7650149178169709,
                    "enable_writes": False,
                    "monthly_spend_ceiling_cents": 7715874034110697,
                    "workspace_id": "workspaceId"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().configure_writes)(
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

    def connect_account(  # type: ignore[override]
        self,
        *,
        input: ConnectAdAccountInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ConnectAdAccountResponse]:
        """
        Adds an ad account, which starts as read-only. The Peal app calls this for you after sign-in on the ad network.

        Parameters
        ----------
        input : ConnectAdAccountInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ConnectAdAccountResponse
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
            await client.ads.connect_account(
                input={
                    "ad_account_id": "adAccountId",
                    "default_attribution_window": "1d_view_7d_click",
                    "display_name": "displayName",
                    "external_account_id": "externalAccountId",
                    "network": "meta",
                    "vault_ref": "vaultRef",
                    "workspace_id": "workspaceId"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().connect_account)(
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

    def disconnect_account(  # type: ignore[override]
        self,
        *,
        input: DisconnectAdAccountInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CommandReceipt]:
        """
        Disconnects an ad account and deletes its stored access.

        Parameters
        ----------
        input : DisconnectAdAccountInput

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
            await client.ads.disconnect_account(
                input={
                    "ad_account_id": "adAccountId",
                    "workspace_id": "workspaceId"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().disconnect_account)(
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

    def propose_change(  # type: ignore[override]
        self,
        *,
        input: ProposeAdChangeInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[ProposeAdChangeResponse]:
        """
        Creates a Change Sheet that waits for an owner's approval. Nothing changes on the ad network until then.

        Parameters
        ----------
        input : ProposeAdChangeInput

        command_id : typing.Optional[str]
            Makes retries safe. Send the same ID with the same input and Peal applies it once.

        consistency : typing.Optional[ConsistencyMode]
            `strong` waits until lists include this change. `eventual` returns right away.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProposeAdChangeResponse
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
            await client.ads.propose_change(
                command_id="cmd_propose_meta_01",
                input={
                    "ad_account_id": "ad_meta_northstar",
                    "campaign_id": "cmp_meta_retarg",
                    "current_value": "$100/day",
                    "estimated_daily_spend_delta_cents": 2000,
                    "field": "dailyBudgetUsd",
                    "kind": "updateBudget",
                    "linked_post_id": "linkedPostId",
                    "network": "meta",
                    "proposal_id": "prop_meta_01",
                    "proposed_daily_budget_cents": 12000,
                    "proposed_value": "$120/day",
                    "rationale": "Return on ad spend reached 3.8x over the last seven days.",
                    "target_ref": "adset_q4_retarg",
                    "workspace_id": "ws_northstar"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().propose_change)(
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

    def reject_change(  # type: ignore[override]
        self,
        *,
        input: RejectAdChangeInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CommandReceipt]:
        """
        Rejects a proposed ad change, with a reason.

        Parameters
        ----------
        input : RejectAdChangeInput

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
            await client.ads.reject_change(
                input={
                    "proposal_id": "proposalId",
                    "reason": "reason",
                    "workspace_id": "workspaceId"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().reject_change)(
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

    def rollback_change(  # type: ignore[override]
        self,
        *,
        input: RollbackAdChangeInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[CommandReceipt]:
        """
        Restores the value from before a verified change.

        Parameters
        ----------
        input : RollbackAdChangeInput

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
            await client.ads.rollback_change(
                command_id="cmd_rollback_prop_meta_01",
                consistency="strong",
                input={
                    "proposal_id": "prop_meta_01",
                    "workspace_id": "ws_northstar"
                },
            )


        asyncio.run(main())
        """
        return to_async(super().rollback_change)(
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

    def get(  # type: ignore[override]
        self,
        key: str,
        *,
        stream: Optional[str] = SENTINEL,
        version: Optional[int] = SENTINEL,
        sig: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[GetAdsResponse]:
        """
        Returns connected ad accounts, campaigns, and proposed changes.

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
        GetAdsResponse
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
            await client.ads.get(
                key="key",
                stream="stream",
                version=4,
                sig="sig",
            )


        asyncio.run(main())
        """
        return to_async(super().get)(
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

    def watch(  # type: ignore[override]
        self, key: str, *, request_options: Optional[RequestOptions] = None
    ) -> AsyncStream[WatchAdsResponse]:
        """
        Sends the current ad accounts and proposed changes, then again whenever something changes.

        Parameters
        ----------
        key : str
            Your workspace's ID, such as `ws_northstar`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncStream[WatchAdsResponse]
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
            async for chunk in client.ads.watch(
                key="key",
            ):
                print(chunk)


        asyncio.run(main())
        """
        sync_stream = super().watch(key, request_options=request_options)

        async def _events():
            sync_events = sync_stream.with_metadata()
            exhausted = object()
            closing = threading.Event()

            def pull():
                try:
                    return next(sync_events, exhausted)
                finally:
                    if closing.is_set():
                        sync_events.close()

            try:
                while True:
                    event = await asyncio.to_thread(pull)
                    if event is exhausted:
                        return
                    yield event
            finally:
                closing.set()
                try:
                    sync_events.close()
                except ValueError as error:
                    if "already executing" not in str(error):
                        raise

        return AsyncStream(events=_events)


class AsyncRawAdsClient:
    """
    Async raw-response client for AsyncAdsClient.
    """

    def __init__(self, client: AsyncAdsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def propose_change_sheet(
        self,
        *,
        ad_account_id: str,
        currency: str,
        current_value: str,
        field: str,
        kind: AdChangeKind,
        network: AdNetwork,
        proposed_value: str,
        rationale: str,
        target_ref: str,
        current_daily_budget_minor_units: Optional[int] = SENTINEL,
        proposed_daily_budget_minor_units: Optional[int] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ProposeChangeSheetAdsResponse]:
        data = await AsyncAdsClient.propose_change_sheet(
            self._client,
            ad_account_id=ad_account_id,
            currency=currency,
            current_value=current_value,
            field=field,
            kind=kind,
            network=network,
            proposed_value=proposed_value,
            rationale=rationale,
            target_ref=target_ref,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "current_daily_budget_minor_units": current_daily_budget_minor_units,
                        "proposed_daily_budget_minor_units": proposed_daily_budget_minor_units,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def get_change_sheet(
        self, change_sheet_id: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[GetChangeSheetAdsResponse]:
        data = await AsyncAdsClient.get_change_sheet(
            self._client, change_sheet_id, request_options=request_options
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def approve_change(
        self,
        *,
        input: ApproveAdChangeInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = await AsyncAdsClient.approve_change(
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

    async def configure_writes(
        self,
        *,
        input: ConfigureAdAccountWritesInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = await AsyncAdsClient.configure_writes(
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

    async def connect_account(
        self,
        *,
        input: ConnectAdAccountInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ConnectAdAccountResponse]:
        data = await AsyncAdsClient.connect_account(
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

    async def disconnect_account(
        self,
        *,
        input: DisconnectAdAccountInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = await AsyncAdsClient.disconnect_account(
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

    async def propose_change(
        self,
        *,
        input: ProposeAdChangeInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[ProposeAdChangeResponse]:
        data = await AsyncAdsClient.propose_change(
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

    async def reject_change(
        self,
        *,
        input: RejectAdChangeInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = await AsyncAdsClient.reject_change(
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

    async def rollback_change(
        self,
        *,
        input: RollbackAdChangeInputParams,
        command_id: Union[str, None] = SENTINEL,
        consistency: Optional[ConsistencyMode] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[CommandReceipt]:
        data = await AsyncAdsClient.rollback_change(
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

    async def get(
        self,
        key: str,
        *,
        stream: Optional[str] = SENTINEL,
        version: Optional[int] = SENTINEL,
        sig: Optional[str] = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[GetAdsResponse]:
        data = await AsyncAdsClient.get(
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

    def watch(
        self, key: str, *, request_options: Optional[RequestOptions] = None
    ) -> HttpResponse[AsyncStream[WatchAdsResponse]]:
        _call_client = self._client._for_one_call()
        data = AsyncAdsClient.watch(_call_client, key, request_options=request_options)
        return HttpResponse(
            data=data, response_source=lambda: _call_client._last_response
        )
