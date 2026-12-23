"""Lazy model exports.

Names are resolved on first attribute access via PEP 562 ``__getattr__``,
then cached in module globals. Avoids the multi-second eager-import cost
on SDKs with thousands of generated models.
"""

import importlib
import threading
import typing

import pydantic

from .utils import base_model as _base_model

if typing.TYPE_CHECKING:
    from .accept_invitation_request import (
        AcceptInvitationRequest as AcceptInvitationRequest,
    )
    from .command_receipt import CommandReceipt as CommandReceipt
    from .change_member_role_request import (
        ChangeMemberRoleRequest as ChangeMemberRoleRequest,
    )
    from .create_workspace_request import (
        CreateWorkspaceRequest as CreateWorkspaceRequest,
    )
    from .create_workspace_response import (
        CreateWorkspaceResponse as CreateWorkspaceResponse,
        CreateWorkspaceResponseReply as CreateWorkspaceResponseReply,
    )
    from .erase_workspace_request import EraseWorkspaceRequest as EraseWorkspaceRequest
    from .invite_member_request import InviteMemberRequest as InviteMemberRequest
    from .issue_api_key_request import IssueApiKeyRequest as IssueApiKeyRequest
    from .issue_api_key_response import (
        IssueApiKeyResponse as IssueApiKeyResponse,
        IssueApiKeyResponseReply as IssueApiKeyResponseReply,
    )
    from .remove_member_request import RemoveMemberRequest as RemoveMemberRequest
    from .rename_workspace_request import (
        RenameWorkspaceRequest as RenameWorkspaceRequest,
    )
    from .revoke_api_key_request import RevokeApiKeyRequest as RevokeApiKeyRequest
    from .revoke_invitation_request import (
        RevokeInvitationRequest as RevokeInvitationRequest,
    )
    from .get_keys_workspaces_response import (
        GetKeysWorkspacesResponse as GetKeysWorkspacesResponse,
        GetKeysWorkspacesResponseApiKeysValue as GetKeysWorkspacesResponseApiKeysValue,
        GetKeysWorkspacesResponseOauthClientsValue as GetKeysWorkspacesResponseOauthClientsValue,
    )
    from .get_members_workspaces_response import (
        GetMembersWorkspacesResponse as GetMembersWorkspacesResponse,
        GetMembersWorkspacesResponseInvitationsValue as GetMembersWorkspacesResponseInvitationsValue,
    )
    from .propose_change_sheet_request import (
        ProposeChangeSheetRequest as ProposeChangeSheetRequest,
    )
    from .propose_change_sheet_ads_response import (
        ProposeChangeSheetAdsResponse as ProposeChangeSheetAdsResponse,
    )
    from .get_change_sheet_ads_response import (
        GetChangeSheetAdsResponse as GetChangeSheetAdsResponse,
    )
    from .approve_ad_change_request import (
        ApproveAdChangeRequest as ApproveAdChangeRequest,
    )
    from .configure_ad_account_writes_request import (
        ConfigureAdAccountWritesRequest as ConfigureAdAccountWritesRequest,
    )
    from .connect_ad_account_request import (
        ConnectAdAccountRequest as ConnectAdAccountRequest,
    )
    from .connect_ad_account_response import (
        ConnectAdAccountResponse as ConnectAdAccountResponse,
        ConnectAdAccountResponseReply as ConnectAdAccountResponseReply,
    )
    from .disconnect_ad_account_request import (
        DisconnectAdAccountRequest as DisconnectAdAccountRequest,
    )
    from .propose_ad_change_request import (
        ProposeAdChangeRequest as ProposeAdChangeRequest,
    )
    from .propose_ad_change_response import (
        ProposeAdChangeResponse as ProposeAdChangeResponse,
        ProposeAdChangeResponseReply as ProposeAdChangeResponseReply,
    )
    from .reject_ad_change_request import RejectAdChangeRequest as RejectAdChangeRequest
    from .rollback_ad_change_request import (
        RollbackAdChangeRequest as RollbackAdChangeRequest,
    )
    from .get_ads_response import (
        GetAdsResponse as GetAdsResponse,
        GetAdsResponseAccountsValue as GetAdsResponseAccountsValue,
        GetAdsResponseProposalsValue as GetAdsResponseProposalsValue,
    )
    from .watch_ads_response import WatchAdsResponse as WatchAdsResponse
    from .organic_accounts_analytics_response import (
        OrganicAccountsAnalyticsResponse as OrganicAccountsAnalyticsResponse,
        OrganicAccountsAnalyticsResponseStrictSeparationInvariant as OrganicAccountsAnalyticsResponseStrictSeparationInvariant,
    )
    from .paid_ads_analytics_response import (
        PaidAdsAnalyticsResponse as PaidAdsAnalyticsResponse,
        PaidAdsAnalyticsResponseStrictSeparationInvariant as PaidAdsAnalyticsResponseStrictSeparationInvariant,
    )
    from .get_delta_analytics_response import (
        GetDeltaAnalyticsResponse as GetDeltaAnalyticsResponse,
    )
    from .organic_posts_analytics_ready_response import (
        OrganicPostsAnalyticsReadyResponse as OrganicPostsAnalyticsReadyResponse,
        OrganicPostsAnalyticsReadyResponseBackfillPending as OrganicPostsAnalyticsReadyResponseBackfillPending,
        OrganicPostsAnalyticsReadyResponseStrictSeparationInvariant as OrganicPostsAnalyticsReadyResponseStrictSeparationInvariant,
    )
    from .analytics_backfill_pending_response import (
        AnalyticsBackfillPendingResponse as AnalyticsBackfillPendingResponse,
        AnalyticsBackfillPendingResponseBackfillPending as AnalyticsBackfillPendingResponseBackfillPending,
        AnalyticsBackfillPendingResponseStrictSeparationInvariant as AnalyticsBackfillPendingResponseStrictSeparationInvariant,
    )
    from .get_analytics_response import (
        GetAnalyticsResponse as GetAnalyticsResponse,
        GetAnalyticsResponseOrganicPostsValue as GetAnalyticsResponseOrganicPostsValue,
        GetAnalyticsResponseOrganicPostsValueSource as GetAnalyticsResponseOrganicPostsValueSource,
    )
    from .cancel_post_request import CancelPostRequest as CancelPostRequest
    from .create_post_request import CreatePostRequest as CreatePostRequest
    from .create_post_response import (
        CreatePostResponse as CreatePostResponse,
        CreatePostResponseReply as CreatePostResponseReply,
    )
    from .retry_target_posts_response import (
        RetryTargetPostsResponse as RetryTargetPostsResponse,
    )
    from .validate_post_request import (
        ValidatePostRequest as ValidatePostRequest,
        ValidatePostRequestPartsItem as ValidatePostRequestPartsItem,
        ValidatePostRequestTargetsItem as ValidatePostRequestTargetsItem,
        ValidatePostRequestPartsItemMediaItem as ValidatePostRequestPartsItemMediaItem,
    )
    from .validate_posts_response import ValidatePostsResponse as ValidatePostsResponse
    from .review_post_request import ReviewPostRequest as ReviewPostRequest
    from .schedule_post_request import SchedulePostRequest as SchedulePostRequest
    from .submit_post_for_review_request import (
        SubmitPostForReviewRequest as SubmitPostForReviewRequest,
    )
    from .update_post_request import UpdatePostRequest as UpdatePostRequest
    from .get_posts_response import (
        GetPostsResponse as GetPostsResponse,
        GetPostsResponsePostsValue as GetPostsResponsePostsValue,
        GetPostsResponsePostsValuePartsItem as GetPostsResponsePostsValuePartsItem,
        GetPostsResponsePostsValueStatus as GetPostsResponsePostsValueStatus,
        GetPostsResponsePostsValueTargetsItem as GetPostsResponsePostsValueTargetsItem,
        GetPostsResponsePostsValueTargetsItemOverridePartsItem as GetPostsResponsePostsValueTargetsItemOverridePartsItem,
        GetPostsResponsePostsValueTargetsItemStatus as GetPostsResponsePostsValueTargetsItemStatus,
    )
    from .watch_posts_response import WatchPostsResponse as WatchPostsResponse
    from .cancel_subscription_request import (
        CancelSubscriptionRequest as CancelSubscriptionRequest,
    )
    from .configure_x_guardrail_request import (
        ConfigureXGuardrailRequest as ConfigureXGuardrailRequest,
    )
    from .remove_payment_method_request import (
        RemovePaymentMethodRequest as RemovePaymentMethodRequest,
    )
    from .get_usage_billing_response import (
        GetUsageBillingResponse as GetUsageBillingResponse,
    )
    from .get_entitlements_billing_response import (
        GetEntitlementsBillingResponse as GetEntitlementsBillingResponse,
    )
    from .capabilities_envelope import CapabilitiesEnvelope as CapabilitiesEnvelope
    from .configure_queue_slots_request import (
        ConfigureQueueSlotsRequest as ConfigureQueueSlotsRequest,
    )
    from .get_slots_queues_response import (
        GetSlotsQueuesResponse as GetSlotsQueuesResponse,
        GetSlotsQueuesResponseSlotsItem as GetSlotsQueuesResponseSlotsItem,
        GetSlotsQueuesResponseSlotsItemTime as GetSlotsQueuesResponseSlotsItemTime,
    )
    from .create_connect_session_request import (
        CreateConnectSessionRequest as CreateConnectSessionRequest,
        CreateConnectSessionRequestCredentialsMode as CreateConnectSessionRequestCredentialsMode,
    )
    from .create_connect_sessions_response import (
        CreateConnectSessionsResponse as CreateConnectSessionsResponse,
    )
    from .get_connect_sessions_response import (
        GetConnectSessionsResponse as GetConnectSessionsResponse,
    )
    from .finalize_connect_session_request import (
        FinalizeConnectSessionRequest as FinalizeConnectSessionRequest,
    )
    from .finalize_connect_sessions_response import (
        FinalizeConnectSessionsResponse as FinalizeConnectSessionsResponse,
    )
    from .bluesky_app_password_connect_request import (
        BlueskyAppPasswordConnectRequest as BlueskyAppPasswordConnectRequest,
    )
    from .connect_bluesky_app_password_connections_response import (
        ConnectBlueskyAppPasswordConnectionsResponse as ConnectBlueskyAppPasswordConnectionsResponse,
    )
    from .connect_social_account_request import (
        ConnectSocialAccountRequest as ConnectSocialAccountRequest,
    )
    from .connect_social_account_response import (
        ConnectSocialAccountResponse as ConnectSocialAccountResponse,
        ConnectSocialAccountResponseReply as ConnectSocialAccountResponseReply,
    )
    from .create_connect_link_request import (
        CreateConnectLinkRequest as CreateConnectLinkRequest,
    )
    from .create_connect_link_response import (
        CreateConnectLinkResponse as CreateConnectLinkResponse,
        CreateConnectLinkResponseReply as CreateConnectLinkResponseReply,
    )
    from .disconnect_social_account_request import (
        DisconnectSocialAccountRequest as DisconnectSocialAccountRequest,
    )
    from .revoke_connect_link_request import (
        RevokeConnectLinkRequest as RevokeConnectLinkRequest,
    )
    from .set_x_analytics_opt_in_request import (
        SetXAnalyticsOptInRequest as SetXAnalyticsOptInRequest,
    )
    from .get_connections_response import (
        GetConnectionsResponse as GetConnectionsResponse,
        GetConnectionsResponseConnectLinksValue as GetConnectionsResponseConnectLinksValue,
        GetConnectionsResponseConnectionsValue as GetConnectionsResponseConnectionsValue,
        GetConnectionsResponseConnectionsValueStatus as GetConnectionsResponseConnectionsValueStatus,
    )
    from .watch_connections_response import (
        WatchConnectionsResponse as WatchConnectionsResponse,
    )
    from .create_review_batch_request import (
        CreateReviewBatchRequest as CreateReviewBatchRequest,
    )
    from .create_review_batch_response import (
        CreateReviewBatchResponse as CreateReviewBatchResponse,
        CreateReviewBatchResponseReply as CreateReviewBatchResponseReply,
    )
    from .record_review_decision_request import (
        RecordReviewDecisionRequest as RecordReviewDecisionRequest,
    )
    from .revoke_review_batch_request import (
        RevokeReviewBatchRequest as RevokeReviewBatchRequest,
    )
    from .get_reviews_response import (
        GetReviewsResponse as GetReviewsResponse,
        GetReviewsResponseBatchesValue as GetReviewsResponseBatchesValue,
        GetReviewsResponseBatchesValueStatus as GetReviewsResponseBatchesValueStatus,
    )
    from .delete_media_asset_request import (
        DeleteMediaAssetRequest as DeleteMediaAssetRequest,
    )
    from .mark_media_ready_request import MarkMediaReadyRequest as MarkMediaReadyRequest
    from .ingest_media_from_url_request import (
        IngestMediaFromUrlRequest as IngestMediaFromUrlRequest,
    )
    from .from_url_media_response import FromUrlMediaResponse as FromUrlMediaResponse
    from .initiate_media_upload_request import (
        InitiateMediaUploadRequest as InitiateMediaUploadRequest,
    )
    from .initiate_upload_media_response import (
        InitiateUploadMediaResponse as InitiateUploadMediaResponse,
    )
    from .abort_upload_media_response import (
        AbortUploadMediaResponse as AbortUploadMediaResponse,
    )
    from .complete_media_upload_request import (
        CompleteMediaUploadRequest as CompleteMediaUploadRequest,
        CompleteMediaUploadRequestPartsItem as CompleteMediaUploadRequestPartsItem,
    )
    from .complete_upload_media_response import (
        CompleteUploadMediaResponse as CompleteUploadMediaResponse,
    )
    from .resign_media_parts_request import (
        ResignMediaPartsRequest as ResignMediaPartsRequest,
    )
    from .resign_upload_parts_media_response import (
        ResignUploadPartsMediaResponse as ResignUploadPartsMediaResponse,
        ResignUploadPartsMediaResponseData as ResignUploadPartsMediaResponseData,
        ResignUploadPartsMediaResponseDataPartsItem as ResignUploadPartsMediaResponseDataPartsItem,
    )
    from .reserve_media_upload_request import (
        ReserveMediaUploadRequest as ReserveMediaUploadRequest,
    )
    from .reserve_media_upload_response import (
        ReserveMediaUploadResponse as ReserveMediaUploadResponse,
        ReserveMediaUploadResponseReply as ReserveMediaUploadResponseReply,
    )
    from .list_profiles_response import ListProfilesResponse as ListProfilesResponse
    from .create_profile_request import CreateProfileRequest as CreateProfileRequest
    from .create_profiles_response import (
        CreateProfilesResponse as CreateProfilesResponse,
    )
    from .get_profiles_response import GetProfilesResponse as GetProfilesResponse
    from .upsert_profile_body import UpsertProfileBody as UpsertProfileBody
    from .upsert_by_external_id_profiles_response import (
        UpsertByExternalIdProfilesResponse as UpsertByExternalIdProfilesResponse,
    )
    from .register_webhook_endpoint_request import (
        RegisterWebhookEndpointRequest as RegisterWebhookEndpointRequest,
    )
    from .register_webhook_endpoint_response import (
        RegisterWebhookEndpointResponse as RegisterWebhookEndpointResponse,
        RegisterWebhookEndpointResponseReply as RegisterWebhookEndpointResponseReply,
    )
    from .revoke_webhook_endpoint_request import (
        RevokeWebhookEndpointRequest as RevokeWebhookEndpointRequest,
    )
    from .replay_delivery_webhooks_response import (
        ReplayDeliveryWebhooksResponse as ReplayDeliveryWebhooksResponse,
    )
    from .send_test_webhook_request import (
        SendTestWebhookRequest as SendTestWebhookRequest,
    )
    from .send_test_webhooks_response import (
        SendTestWebhooksResponse as SendTestWebhooksResponse,
    )
    from .list_webhooks_response import (
        ListWebhooksResponse as ListWebhooksResponse,
        ListWebhooksResponseEndpointsValue as ListWebhooksResponseEndpointsValue,
    )
    from .reject_change_sheet_request import (
        RejectChangeSheetRequest as RejectChangeSheetRequest,
    )
    from .ad_account_safety import (
        AdAccountSafety as AdAccountSafety,
        AdAccountSafetyStatus as AdAccountSafetyStatus,
    )
    from .update_ad_account_safety_request import (
        UpdateAdAccountSafetyRequest as UpdateAdAccountSafetyRequest,
    )
    from .ad_connect_session import (
        AdConnectSession as AdConnectSession,
        AdConnectSessionStatus as AdConnectSessionStatus,
    )
    from .create_ad_connect_session_request import (
        CreateAdConnectSessionRequest as CreateAdConnectSessionRequest,
    )
    from .approve_post_response import (
        ApprovePostResponse as ApprovePostResponse,
        ApprovePostResponseStatus as ApprovePostResponseStatus,
    )
    from .forbidden_error_body import (
        ForbiddenErrorBody as ForbiddenErrorBody,
        ForbiddenErrorBody_Forbidden as ForbiddenErrorBody_Forbidden,
        ForbiddenErrorBody_HumanSessionRequired as ForbiddenErrorBody_HumanSessionRequired,
    )
    from .unprocessable_entity_error_body import (
        UnprocessableEntityErrorBody as UnprocessableEntityErrorBody,
        UnprocessableEntityErrorBody_PostNotFound as UnprocessableEntityErrorBody_PostNotFound,
        UnprocessableEntityErrorBody_PostNotEditable as UnprocessableEntityErrorBody_PostNotEditable,
        UnprocessableEntityErrorBody_EmptyPostParts as UnprocessableEntityErrorBody_EmptyPostParts,
        UnprocessableEntityErrorBody_EmptyPostTargets as UnprocessableEntityErrorBody_EmptyPostTargets,
        UnprocessableEntityErrorBody_ConsistencyTimeout as UnprocessableEntityErrorBody_ConsistencyTimeout,
        UnprocessableEntityErrorBody_CommandIdReused as UnprocessableEntityErrorBody_CommandIdReused,
    )
    from .consistency_mode import ConsistencyMode as ConsistencyMode
    from .accept_invitation_input import AcceptInvitationInput as AcceptInvitationInput
    from .stream_commit import StreamCommit as StreamCommit
    from .change_member_role_input import ChangeMemberRoleInput as ChangeMemberRoleInput
    from .workspace_role import WorkspaceRole as WorkspaceRole
    from .create_workspace_input import CreateWorkspaceInput as CreateWorkspaceInput
    from .erase_workspace_input import EraseWorkspaceInput as EraseWorkspaceInput
    from .invite_member_input import InviteMemberInput as InviteMemberInput
    from .issue_api_key_input import IssueApiKeyInput as IssueApiKeyInput
    from .api_scope import ApiScope as ApiScope
    from .remove_member_input import RemoveMemberInput as RemoveMemberInput
    from .rename_workspace_input import RenameWorkspaceInput as RenameWorkspaceInput
    from .revoke_api_key_input import RevokeApiKeyInput as RevokeApiKeyInput
    from .revoke_invitation_input import RevokeInvitationInput as RevokeInvitationInput
    from .ad_change_kind import AdChangeKind as AdChangeKind
    from .ad_network import AdNetwork as AdNetwork
    from .ad_change_sheet import (
        AdChangeSheet as AdChangeSheet,
        AdChangeSheetProposedByKind as AdChangeSheetProposedByKind,
    )
    from .ad_change_status import AdChangeStatus as AdChangeStatus
    from .approve_ad_change_input import ApproveAdChangeInput as ApproveAdChangeInput
    from .configure_ad_account_writes_input import (
        ConfigureAdAccountWritesInput as ConfigureAdAccountWritesInput,
    )
    from .connect_ad_account_input import ConnectAdAccountInput as ConnectAdAccountInput
    from .attribution_window import AttributionWindow as AttributionWindow
    from .disconnect_ad_account_input import (
        DisconnectAdAccountInput as DisconnectAdAccountInput,
    )
    from .propose_ad_change_input import ProposeAdChangeInput as ProposeAdChangeInput
    from .reject_ad_change_input import RejectAdChangeInput as RejectAdChangeInput
    from .rollback_ad_change_input import RollbackAdChangeInput as RollbackAdChangeInput
    from .ad_spend_ceiling import AdSpendCeiling as AdSpendCeiling
    from .ad_account_status import AdAccountStatus as AdAccountStatus
    from .organic_account_metric_snapshot import (
        OrganicAccountMetricSnapshot as OrganicAccountMetricSnapshot,
        OrganicAccountMetricSnapshotScope as OrganicAccountMetricSnapshotScope,
    )
    from .pagination_meta import PaginationMeta as PaginationMeta
    from .social_platform import SocialPlatform as SocialPlatform
    from .paid_ad_daily_metric import (
        PaidAdDailyMetric as PaidAdDailyMetric,
        PaidAdDailyMetricScope as PaidAdDailyMetricScope,
    )
    from .analytics_delta_page import (
        AnalyticsDeltaPage as AnalyticsDeltaPage,
        AnalyticsDeltaPageStrictSeparationInvariant as AnalyticsDeltaPageStrictSeparationInvariant,
    )
    from .organic_post_metric_snapshot import (
        OrganicPostMetricSnapshot as OrganicPostMetricSnapshot,
        OrganicPostMetricSnapshotScope as OrganicPostMetricSnapshotScope,
    )
    from .analytics_granularity import AnalyticsGranularity as AnalyticsGranularity
    from .ad_performance_row import AdPerformanceRow as AdPerformanceRow
    from .cancel_post_input import CancelPostInput as CancelPostInput
    from .create_post_input import (
        CreatePostInput as CreatePostInput,
        CreatePostInputPartsItem as CreatePostInputPartsItem,
        CreatePostInputTargetsItem as CreatePostInputTargetsItem,
        CreatePostInputTargetsItemOverridePartsItem as CreatePostInputTargetsItemOverridePartsItem,
    )
    from .target_options import TargetOptions as TargetOptions
    from .linked_in_options import LinkedInOptions as LinkedInOptions
    from .x_options import XOptions as XOptions
    from .instagram_options import InstagramOptions as InstagramOptions
    from .facebook_options import FacebookOptions as FacebookOptions
    from .tik_tok_options import TikTokOptions as TikTokOptions
    from .you_tube_options import YouTubeOptions as YouTubeOptions
    from .threads_options import ThreadsOptions as ThreadsOptions
    from .bluesky_options import BlueskyOptions as BlueskyOptions
    from .linked_in_mention import LinkedInMention as LinkedInMention
    from .linked_in_visibility import LinkedInVisibility as LinkedInVisibility
    from .x_reply_settings import XReplySettings as XReplySettings
    from .instagram_format import InstagramFormat as InstagramFormat
    from .instagram_trial_reel import InstagramTrialReel as InstagramTrialReel
    from .facebook_format import FacebookFormat as FacebookFormat
    from .tik_tok_delivery_mode import TikTokDeliveryMode as TikTokDeliveryMode
    from .tik_tok_privacy_level import TikTokPrivacyLevel as TikTokPrivacyLevel
    from .you_tube_license import YouTubeLicense as YouTubeLicense
    from .you_tube_privacy import YouTubePrivacy as YouTubePrivacy
    from .threads_reply_control import ThreadsReplyControl as ThreadsReplyControl
    from .bluesky_content_label import BlueskyContentLabel as BlueskyContentLabel
    from .bluesky_replies import BlueskyReplies as BlueskyReplies
    from .retry_post_target_response import (
        RetryPostTargetResponse as RetryPostTargetResponse,
        RetryPostTargetResponseStatus as RetryPostTargetResponseStatus,
    )
    from .media_type import MediaType as MediaType
    from .validate_post_response import (
        ValidatePostResponse as ValidatePostResponse,
        ValidatePostResponseIssuesItem as ValidatePostResponseIssuesItem,
        ValidatePostResponseWarningsItem as ValidatePostResponseWarningsItem,
    )
    from .review_post_input import (
        ReviewPostInput as ReviewPostInput,
        ReviewPostInputDecision as ReviewPostInputDecision,
    )
    from .schedule_post_input import SchedulePostInput as SchedulePostInput
    from .submit_post_for_review_input import (
        SubmitPostForReviewInput as SubmitPostForReviewInput,
    )
    from .update_post_input import (
        UpdatePostInput as UpdatePostInput,
        UpdatePostInputPartsItem as UpdatePostInputPartsItem,
        UpdatePostInputTargetsItem as UpdatePostInputTargetsItem,
        UpdatePostInputTargetsItemOverridePartsItem as UpdatePostInputTargetsItemOverridePartsItem,
    )
    from .cancel_subscription_input import (
        CancelSubscriptionInput as CancelSubscriptionInput,
    )
    from .configure_x_guardrail_input import (
        ConfigureXGuardrailInput as ConfigureXGuardrailInput,
    )
    from .x_billing_mode import XBillingMode as XBillingMode
    from .remove_payment_method_input import (
        RemovePaymentMethodInput as RemovePaymentMethodInput,
    )
    from .usage_summary import UsageSummary as UsageSummary
    from .plan_tier import PlanTier as PlanTier
    from .capabilities_response import (
        CapabilitiesResponse as CapabilitiesResponse,
        CapabilitiesResponseAds as CapabilitiesResponseAds,
        CapabilitiesResponseMode as CapabilitiesResponseMode,
        CapabilitiesResponseSocial as CapabilitiesResponseSocial,
    )
    from .ad_network_capability import (
        AdNetworkCapability as AdNetworkCapability,
        AdNetworkCapabilityPausedByDefault as AdNetworkCapabilityPausedByDefault,
    )
    from .platform_capability_state import (
        PlatformCapabilityState as PlatformCapabilityState,
    )
    from .social_platform_capability import (
        SocialPlatformCapability as SocialPlatformCapability,
    )
    from .credentials_mode import CredentialsMode as CredentialsMode
    from .configure_queue_slots_input import (
        ConfigureQueueSlotsInput as ConfigureQueueSlotsInput,
        ConfigureQueueSlotsInputSlotsItem as ConfigureQueueSlotsInputSlotsItem,
        ConfigureQueueSlotsInputSlotsItemTime as ConfigureQueueSlotsInputSlotsItemTime,
    )
    from .connect_session import (
        ConnectSession as ConnectSession,
        ConnectSessionCandidatesItem as ConnectSessionCandidatesItem,
        ConnectSessionStatus as ConnectSessionStatus,
    )
    from .bluesky_connection import (
        BlueskyConnection as BlueskyConnection,
        BlueskyConnectionCredentialsMode as BlueskyConnectionCredentialsMode,
        BlueskyConnectionPlatform as BlueskyConnectionPlatform,
        BlueskyConnectionStatus as BlueskyConnectionStatus,
    )
    from .connect_social_account_input import (
        ConnectSocialAccountInput as ConnectSocialAccountInput,
    )
    from .social_login_kind import SocialLoginKind as SocialLoginKind
    from .create_connect_link_input import (
        CreateConnectLinkInput as CreateConnectLinkInput,
    )
    from .disconnect_social_account_input import (
        DisconnectSocialAccountInput as DisconnectSocialAccountInput,
    )
    from .revoke_connect_link_input import (
        RevokeConnectLinkInput as RevokeConnectLinkInput,
    )
    from .set_x_analytics_opt_in_input import (
        SetXAnalyticsOptInInput as SetXAnalyticsOptInInput,
    )
    from .create_review_batch_input import (
        CreateReviewBatchInput as CreateReviewBatchInput,
    )
    from .record_review_decision_input import (
        RecordReviewDecisionInput as RecordReviewDecisionInput,
        RecordReviewDecisionInputDecision as RecordReviewDecisionInputDecision,
    )
    from .revoke_review_batch_input import (
        RevokeReviewBatchInput as RevokeReviewBatchInput,
    )
    from .delete_media_asset_input import DeleteMediaAssetInput as DeleteMediaAssetInput
    from .mark_media_ready_input import MarkMediaReadyInput as MarkMediaReadyInput
    from .media_upload_status import (
        MediaUploadStatus as MediaUploadStatus,
        MediaUploadStatusStatus as MediaUploadStatusStatus,
    )
    from .initiate_media_upload_response import (
        InitiateMediaUploadResponse as InitiateMediaUploadResponse,
        InitiateMediaUploadResponsePartsItem as InitiateMediaUploadResponsePartsItem,
        InitiateMediaUploadResponseUploadMode as InitiateMediaUploadResponseUploadMode,
        InitiateMediaUploadResponseZeroRecompression as InitiateMediaUploadResponseZeroRecompression,
    )
    from .reserve_media_upload_input import (
        ReserveMediaUploadInput as ReserveMediaUploadInput,
    )
    from .profile import Profile as Profile
    from .register_webhook_endpoint_input import (
        RegisterWebhookEndpointInput as RegisterWebhookEndpointInput,
        RegisterWebhookEndpointInputEventsItem as RegisterWebhookEndpointInputEventsItem,
    )
    from .revoke_webhook_endpoint_input import (
        RevokeWebhookEndpointInput as RevokeWebhookEndpointInput,
    )
    from .replay_webhook_delivery_response import (
        ReplayWebhookDeliveryResponse as ReplayWebhookDeliveryResponse,
        ReplayWebhookDeliveryResponseStatus as ReplayWebhookDeliveryResponseStatus,
    )
    from .test_webhook_delivery_response import (
        TestWebhookDeliveryResponse as TestWebhookDeliveryResponse,
        TestWebhookDeliveryResponseStatus as TestWebhookDeliveryResponseStatus,
    )
    from .forbidden_encoded import (
        ForbiddenEncoded as ForbiddenEncoded,
        ForbiddenEncodedTag as ForbiddenEncodedTag,
        ForbiddenEncodedData as ForbiddenEncodedData,
    )
    from .human_session_required_encoded import (
        HumanSessionRequiredEncoded as HumanSessionRequiredEncoded,
        HumanSessionRequiredEncodedTag as HumanSessionRequiredEncodedTag,
    )
    from .post_not_found_encoded import (
        PostNotFoundEncoded as PostNotFoundEncoded,
        PostNotFoundEncodedTag as PostNotFoundEncodedTag,
    )
    from .post_not_editable_encoded import (
        PostNotEditableEncoded as PostNotEditableEncoded,
        PostNotEditableEncodedTag as PostNotEditableEncodedTag,
    )
    from .empty_post_parts_encoded import (
        EmptyPostPartsEncoded as EmptyPostPartsEncoded,
        EmptyPostPartsEncodedTag as EmptyPostPartsEncodedTag,
    )
    from .empty_post_targets_encoded import (
        EmptyPostTargetsEncoded as EmptyPostTargetsEncoded,
        EmptyPostTargetsEncodedTag as EmptyPostTargetsEncodedTag,
    )
    from .consistency_timeout_encoded import (
        ConsistencyTimeoutEncoded as ConsistencyTimeoutEncoded,
        ConsistencyTimeoutEncodedTag as ConsistencyTimeoutEncodedTag,
        ConsistencyTimeoutEncodedData as ConsistencyTimeoutEncodedData,
    )
    from .command_id_reused_encoded import (
        CommandIdReusedEncoded as CommandIdReusedEncoded,
        CommandIdReusedEncodedTag as CommandIdReusedEncodedTag,
    )
    from .not_signed_in_encoded import (
        NotSignedInEncoded as NotSignedInEncoded,
        NotSignedInEncodedTag as NotSignedInEncodedTag,
        NotSignedInEncodedData as NotSignedInEncodedData,
    )
    from .accept_invitation_forbidden_response import (
        AcceptInvitationForbiddenResponse as AcceptInvitationForbiddenResponse,
        AcceptInvitationForbiddenResponse_Forbidden as AcceptInvitationForbiddenResponse_Forbidden,
        AcceptInvitationForbiddenResponse_HumanSessionRequired as AcceptInvitationForbiddenResponse_HumanSessionRequired,
        AcceptInvitationForbiddenResponseData as AcceptInvitationForbiddenResponseData,
    )
    from .accept_invitation_unprocessable_entity_response import (
        AcceptInvitationUnprocessableEntityResponse as AcceptInvitationUnprocessableEntityResponse,
        AcceptInvitationUnprocessableEntityResponse_WorkspaceNotActive as AcceptInvitationUnprocessableEntityResponse_WorkspaceNotActive,
        AcceptInvitationUnprocessableEntityResponse_InvitationNotFound as AcceptInvitationUnprocessableEntityResponse_InvitationNotFound,
        AcceptInvitationUnprocessableEntityResponse_MemberAlreadyExists as AcceptInvitationUnprocessableEntityResponse_MemberAlreadyExists,
        AcceptInvitationUnprocessableEntityResponse_ConsistencyTimeout as AcceptInvitationUnprocessableEntityResponse_ConsistencyTimeout,
        AcceptInvitationUnprocessableEntityResponse_CommandIdReused as AcceptInvitationUnprocessableEntityResponse_CommandIdReused,
        AcceptInvitationUnprocessableEntityResponseData as AcceptInvitationUnprocessableEntityResponseData,
    )
    from .change_member_role_forbidden_response import (
        ChangeMemberRoleForbiddenResponse as ChangeMemberRoleForbiddenResponse,
        ChangeMemberRoleForbiddenResponse_Forbidden as ChangeMemberRoleForbiddenResponse_Forbidden,
        ChangeMemberRoleForbiddenResponse_HumanSessionRequired as ChangeMemberRoleForbiddenResponse_HumanSessionRequired,
        ChangeMemberRoleForbiddenResponseData as ChangeMemberRoleForbiddenResponseData,
    )
    from .change_member_role_unprocessable_entity_response import (
        ChangeMemberRoleUnprocessableEntityResponse as ChangeMemberRoleUnprocessableEntityResponse,
        ChangeMemberRoleUnprocessableEntityResponse_WorkspaceNotActive as ChangeMemberRoleUnprocessableEntityResponse_WorkspaceNotActive,
        ChangeMemberRoleUnprocessableEntityResponse_MemberNotFound as ChangeMemberRoleUnprocessableEntityResponse_MemberNotFound,
        ChangeMemberRoleUnprocessableEntityResponse_LastOwnerRequired as ChangeMemberRoleUnprocessableEntityResponse_LastOwnerRequired,
        ChangeMemberRoleUnprocessableEntityResponse_ConsistencyTimeout as ChangeMemberRoleUnprocessableEntityResponse_ConsistencyTimeout,
        ChangeMemberRoleUnprocessableEntityResponse_CommandIdReused as ChangeMemberRoleUnprocessableEntityResponse_CommandIdReused,
        ChangeMemberRoleUnprocessableEntityResponseData as ChangeMemberRoleUnprocessableEntityResponseData,
    )
    from .create_forbidden_response import (
        CreateForbiddenResponse as CreateForbiddenResponse,
        CreateForbiddenResponse_Forbidden as CreateForbiddenResponse_Forbidden,
        CreateForbiddenResponse_HumanSessionRequired as CreateForbiddenResponse_HumanSessionRequired,
        CreateForbiddenResponseData as CreateForbiddenResponseData,
    )
    from .workspaces_create_unprocessable_entity_response import (
        WorkspacesCreateUnprocessableEntityResponse as WorkspacesCreateUnprocessableEntityResponse,
        WorkspacesCreateUnprocessableEntityResponse_WorkspaceAlreadyExists as WorkspacesCreateUnprocessableEntityResponse_WorkspaceAlreadyExists,
        WorkspacesCreateUnprocessableEntityResponse_ConsistencyTimeout as WorkspacesCreateUnprocessableEntityResponse_ConsistencyTimeout,
        WorkspacesCreateUnprocessableEntityResponse_CommandIdReused as WorkspacesCreateUnprocessableEntityResponse_CommandIdReused,
        WorkspacesCreateUnprocessableEntityResponseData as WorkspacesCreateUnprocessableEntityResponseData,
    )
    from .erase_forbidden_response import (
        EraseForbiddenResponse as EraseForbiddenResponse,
        EraseForbiddenResponse_Forbidden as EraseForbiddenResponse_Forbidden,
        EraseForbiddenResponse_HumanSessionRequired as EraseForbiddenResponse_HumanSessionRequired,
        EraseForbiddenResponseData as EraseForbiddenResponseData,
    )
    from .erase_unprocessable_entity_response import (
        EraseUnprocessableEntityResponse as EraseUnprocessableEntityResponse,
        EraseUnprocessableEntityResponse_WorkspaceNotActive as EraseUnprocessableEntityResponse_WorkspaceNotActive,
        EraseUnprocessableEntityResponse_ConsistencyTimeout as EraseUnprocessableEntityResponse_ConsistencyTimeout,
        EraseUnprocessableEntityResponse_CommandIdReused as EraseUnprocessableEntityResponse_CommandIdReused,
        EraseUnprocessableEntityResponseData as EraseUnprocessableEntityResponseData,
    )
    from .invite_member_forbidden_response import (
        InviteMemberForbiddenResponse as InviteMemberForbiddenResponse,
        InviteMemberForbiddenResponse_Forbidden as InviteMemberForbiddenResponse_Forbidden,
        InviteMemberForbiddenResponse_HumanSessionRequired as InviteMemberForbiddenResponse_HumanSessionRequired,
        InviteMemberForbiddenResponseData as InviteMemberForbiddenResponseData,
    )
    from .invite_member_unprocessable_entity_response import (
        InviteMemberUnprocessableEntityResponse as InviteMemberUnprocessableEntityResponse,
        InviteMemberUnprocessableEntityResponse_WorkspaceNotActive as InviteMemberUnprocessableEntityResponse_WorkspaceNotActive,
        InviteMemberUnprocessableEntityResponse_ConsistencyTimeout as InviteMemberUnprocessableEntityResponse_ConsistencyTimeout,
        InviteMemberUnprocessableEntityResponse_CommandIdReused as InviteMemberUnprocessableEntityResponse_CommandIdReused,
        InviteMemberUnprocessableEntityResponseData as InviteMemberUnprocessableEntityResponseData,
    )
    from .issue_api_key_forbidden_response import (
        IssueApiKeyForbiddenResponse as IssueApiKeyForbiddenResponse,
        IssueApiKeyForbiddenResponse_Forbidden as IssueApiKeyForbiddenResponse_Forbidden,
        IssueApiKeyForbiddenResponse_HumanSessionRequired as IssueApiKeyForbiddenResponse_HumanSessionRequired,
        IssueApiKeyForbiddenResponseData as IssueApiKeyForbiddenResponseData,
    )
    from .issue_api_key_unprocessable_entity_response import (
        IssueApiKeyUnprocessableEntityResponse as IssueApiKeyUnprocessableEntityResponse,
        IssueApiKeyUnprocessableEntityResponse_ApiKeyAlreadyExists as IssueApiKeyUnprocessableEntityResponse_ApiKeyAlreadyExists,
        IssueApiKeyUnprocessableEntityResponse_EmptyKeyScopes as IssueApiKeyUnprocessableEntityResponse_EmptyKeyScopes,
        IssueApiKeyUnprocessableEntityResponse_ConsistencyTimeout as IssueApiKeyUnprocessableEntityResponse_ConsistencyTimeout,
        IssueApiKeyUnprocessableEntityResponse_CommandIdReused as IssueApiKeyUnprocessableEntityResponse_CommandIdReused,
        IssueApiKeyUnprocessableEntityResponseData as IssueApiKeyUnprocessableEntityResponseData,
    )
    from .remove_member_forbidden_response import (
        RemoveMemberForbiddenResponse as RemoveMemberForbiddenResponse,
        RemoveMemberForbiddenResponse_Forbidden as RemoveMemberForbiddenResponse_Forbidden,
        RemoveMemberForbiddenResponse_HumanSessionRequired as RemoveMemberForbiddenResponse_HumanSessionRequired,
        RemoveMemberForbiddenResponseData as RemoveMemberForbiddenResponseData,
    )
    from .remove_member_unprocessable_entity_response import (
        RemoveMemberUnprocessableEntityResponse as RemoveMemberUnprocessableEntityResponse,
        RemoveMemberUnprocessableEntityResponse_WorkspaceNotActive as RemoveMemberUnprocessableEntityResponse_WorkspaceNotActive,
        RemoveMemberUnprocessableEntityResponse_MemberNotFound as RemoveMemberUnprocessableEntityResponse_MemberNotFound,
        RemoveMemberUnprocessableEntityResponse_LastOwnerRequired as RemoveMemberUnprocessableEntityResponse_LastOwnerRequired,
        RemoveMemberUnprocessableEntityResponse_ConsistencyTimeout as RemoveMemberUnprocessableEntityResponse_ConsistencyTimeout,
        RemoveMemberUnprocessableEntityResponse_CommandIdReused as RemoveMemberUnprocessableEntityResponse_CommandIdReused,
        RemoveMemberUnprocessableEntityResponseData as RemoveMemberUnprocessableEntityResponseData,
    )
    from .rename_unprocessable_entity_response import (
        RenameUnprocessableEntityResponse as RenameUnprocessableEntityResponse,
        RenameUnprocessableEntityResponse_WorkspaceNotActive as RenameUnprocessableEntityResponse_WorkspaceNotActive,
        RenameUnprocessableEntityResponse_ConsistencyTimeout as RenameUnprocessableEntityResponse_ConsistencyTimeout,
        RenameUnprocessableEntityResponse_CommandIdReused as RenameUnprocessableEntityResponse_CommandIdReused,
        RenameUnprocessableEntityResponseData as RenameUnprocessableEntityResponseData,
    )
    from .revoke_api_key_forbidden_response import (
        RevokeApiKeyForbiddenResponse as RevokeApiKeyForbiddenResponse,
        RevokeApiKeyForbiddenResponse_Forbidden as RevokeApiKeyForbiddenResponse_Forbidden,
        RevokeApiKeyForbiddenResponse_HumanSessionRequired as RevokeApiKeyForbiddenResponse_HumanSessionRequired,
        RevokeApiKeyForbiddenResponseData as RevokeApiKeyForbiddenResponseData,
    )
    from .revoke_api_key_unprocessable_entity_response import (
        RevokeApiKeyUnprocessableEntityResponse as RevokeApiKeyUnprocessableEntityResponse,
        RevokeApiKeyUnprocessableEntityResponse_ApiKeyNotFound as RevokeApiKeyUnprocessableEntityResponse_ApiKeyNotFound,
        RevokeApiKeyUnprocessableEntityResponse_ConsistencyTimeout as RevokeApiKeyUnprocessableEntityResponse_ConsistencyTimeout,
        RevokeApiKeyUnprocessableEntityResponse_CommandIdReused as RevokeApiKeyUnprocessableEntityResponse_CommandIdReused,
        RevokeApiKeyUnprocessableEntityResponseData as RevokeApiKeyUnprocessableEntityResponseData,
    )
    from .revoke_invitation_forbidden_response import (
        RevokeInvitationForbiddenResponse as RevokeInvitationForbiddenResponse,
        RevokeInvitationForbiddenResponse_Forbidden as RevokeInvitationForbiddenResponse_Forbidden,
        RevokeInvitationForbiddenResponse_HumanSessionRequired as RevokeInvitationForbiddenResponse_HumanSessionRequired,
        RevokeInvitationForbiddenResponseData as RevokeInvitationForbiddenResponseData,
    )
    from .revoke_invitation_unprocessable_entity_response import (
        RevokeInvitationUnprocessableEntityResponse as RevokeInvitationUnprocessableEntityResponse,
        RevokeInvitationUnprocessableEntityResponse_WorkspaceNotActive as RevokeInvitationUnprocessableEntityResponse_WorkspaceNotActive,
        RevokeInvitationUnprocessableEntityResponse_InvitationNotFound as RevokeInvitationUnprocessableEntityResponse_InvitationNotFound,
        RevokeInvitationUnprocessableEntityResponse_ConsistencyTimeout as RevokeInvitationUnprocessableEntityResponse_ConsistencyTimeout,
        RevokeInvitationUnprocessableEntityResponse_CommandIdReused as RevokeInvitationUnprocessableEntityResponse_CommandIdReused,
        RevokeInvitationUnprocessableEntityResponseData as RevokeInvitationUnprocessableEntityResponseData,
    )
    from .api_bad_request_error_encoded import (
        ApiBadRequestErrorEncoded as ApiBadRequestErrorEncoded,
        ApiBadRequestErrorEncodedTag as ApiBadRequestErrorEncodedTag,
        ApiBadRequestErrorEncodedError as ApiBadRequestErrorEncodedError,
        ApiBadRequestErrorEncodedData as ApiBadRequestErrorEncodedData,
    )
    from .api_unauthorized_error_encoded import (
        ApiUnauthorizedErrorEncoded as ApiUnauthorizedErrorEncoded,
        ApiUnauthorizedErrorEncodedTag as ApiUnauthorizedErrorEncodedTag,
        ApiUnauthorizedErrorEncodedError as ApiUnauthorizedErrorEncodedError,
        ApiUnauthorizedErrorEncodedData as ApiUnauthorizedErrorEncodedData,
    )
    from .api_forbidden_error_encoded import (
        ApiForbiddenErrorEncoded as ApiForbiddenErrorEncoded,
        ApiForbiddenErrorEncodedTag as ApiForbiddenErrorEncodedTag,
        ApiForbiddenErrorEncodedError as ApiForbiddenErrorEncodedError,
        ApiForbiddenErrorEncodedData as ApiForbiddenErrorEncodedData,
    )
    from .api_not_found_error_encoded import (
        ApiNotFoundErrorEncoded as ApiNotFoundErrorEncoded,
        ApiNotFoundErrorEncodedTag as ApiNotFoundErrorEncodedTag,
        ApiNotFoundErrorEncodedError as ApiNotFoundErrorEncodedError,
        ApiNotFoundErrorEncodedData as ApiNotFoundErrorEncodedData,
    )
    from .api_conflict_error_encoded import (
        ApiConflictErrorEncoded as ApiConflictErrorEncoded,
        ApiConflictErrorEncodedTag as ApiConflictErrorEncodedTag,
        ApiConflictErrorEncodedError as ApiConflictErrorEncodedError,
        ApiConflictErrorEncodedData as ApiConflictErrorEncodedData,
    )
    from .api_service_unavailable_error_encoded import (
        ApiServiceUnavailableErrorEncoded as ApiServiceUnavailableErrorEncoded,
        ApiServiceUnavailableErrorEncodedTag as ApiServiceUnavailableErrorEncodedTag,
        ApiServiceUnavailableErrorEncodedError as ApiServiceUnavailableErrorEncodedError,
        ApiServiceUnavailableErrorEncodedData as ApiServiceUnavailableErrorEncodedData,
    )
    from .approve_change_forbidden_response import (
        ApproveChangeForbiddenResponse as ApproveChangeForbiddenResponse,
        ApproveChangeForbiddenResponse_Forbidden as ApproveChangeForbiddenResponse_Forbidden,
        ApproveChangeForbiddenResponse_HumanSessionRequired as ApproveChangeForbiddenResponse_HumanSessionRequired,
        ApproveChangeForbiddenResponseData as ApproveChangeForbiddenResponseData,
    )
    from .approve_change_unprocessable_entity_response import (
        ApproveChangeUnprocessableEntityResponse as ApproveChangeUnprocessableEntityResponse,
        ApproveChangeUnprocessableEntityResponse_AdAccountNotFound as ApproveChangeUnprocessableEntityResponse_AdAccountNotFound,
        ApproveChangeUnprocessableEntityResponse_ProposalNotFound as ApproveChangeUnprocessableEntityResponse_ProposalNotFound,
        ApproveChangeUnprocessableEntityResponse_ProposalNotPending as ApproveChangeUnprocessableEntityResponse_ProposalNotPending,
        ApproveChangeUnprocessableEntityResponse_AdAccountNotApprovedForWrites as ApproveChangeUnprocessableEntityResponse_AdAccountNotApprovedForWrites,
        ApproveChangeUnprocessableEntityResponse_AdAccountCurrencyUnknown as ApproveChangeUnprocessableEntityResponse_AdAccountCurrencyUnknown,
        ApproveChangeUnprocessableEntityResponse_AdSpendCeilingExceeded as ApproveChangeUnprocessableEntityResponse_AdSpendCeilingExceeded,
        ApproveChangeUnprocessableEntityResponse_ConsistencyTimeout as ApproveChangeUnprocessableEntityResponse_ConsistencyTimeout,
        ApproveChangeUnprocessableEntityResponse_CommandIdReused as ApproveChangeUnprocessableEntityResponse_CommandIdReused,
        ApproveChangeUnprocessableEntityResponseData as ApproveChangeUnprocessableEntityResponseData,
    )
    from .configure_writes_forbidden_response import (
        ConfigureWritesForbiddenResponse as ConfigureWritesForbiddenResponse,
        ConfigureWritesForbiddenResponse_Forbidden as ConfigureWritesForbiddenResponse_Forbidden,
        ConfigureWritesForbiddenResponse_HumanSessionRequired as ConfigureWritesForbiddenResponse_HumanSessionRequired,
        ConfigureWritesForbiddenResponseData as ConfigureWritesForbiddenResponseData,
    )
    from .configure_writes_unprocessable_entity_response import (
        ConfigureWritesUnprocessableEntityResponse as ConfigureWritesUnprocessableEntityResponse,
        ConfigureWritesUnprocessableEntityResponse_AdAccountNotFound as ConfigureWritesUnprocessableEntityResponse_AdAccountNotFound,
        ConfigureWritesUnprocessableEntityResponse_AdAccountDisconnectedError as ConfigureWritesUnprocessableEntityResponse_AdAccountDisconnectedError,
        ConfigureWritesUnprocessableEntityResponse_AdAccountCurrencyUnknown as ConfigureWritesUnprocessableEntityResponse_AdAccountCurrencyUnknown,
        ConfigureWritesUnprocessableEntityResponse_InvalidSpendCeiling as ConfigureWritesUnprocessableEntityResponse_InvalidSpendCeiling,
        ConfigureWritesUnprocessableEntityResponse_ConsistencyTimeout as ConfigureWritesUnprocessableEntityResponse_ConsistencyTimeout,
        ConfigureWritesUnprocessableEntityResponse_CommandIdReused as ConfigureWritesUnprocessableEntityResponse_CommandIdReused,
        ConfigureWritesUnprocessableEntityResponseData as ConfigureWritesUnprocessableEntityResponseData,
    )
    from .connect_account_unprocessable_entity_response import (
        ConnectAccountUnprocessableEntityResponse as ConnectAccountUnprocessableEntityResponse,
        ConnectAccountUnprocessableEntityResponse_ConsistencyTimeout as ConnectAccountUnprocessableEntityResponse_ConsistencyTimeout,
        ConnectAccountUnprocessableEntityResponse_CommandIdReused as ConnectAccountUnprocessableEntityResponse_CommandIdReused,
        ConnectAccountUnprocessableEntityResponseData as ConnectAccountUnprocessableEntityResponseData,
    )
    from .disconnect_account_forbidden_response import (
        DisconnectAccountForbiddenResponse as DisconnectAccountForbiddenResponse,
        DisconnectAccountForbiddenResponse_Forbidden as DisconnectAccountForbiddenResponse_Forbidden,
        DisconnectAccountForbiddenResponse_HumanSessionRequired as DisconnectAccountForbiddenResponse_HumanSessionRequired,
        DisconnectAccountForbiddenResponseData as DisconnectAccountForbiddenResponseData,
    )
    from .disconnect_account_unprocessable_entity_response import (
        DisconnectAccountUnprocessableEntityResponse as DisconnectAccountUnprocessableEntityResponse,
        DisconnectAccountUnprocessableEntityResponse_AdAccountNotFound as DisconnectAccountUnprocessableEntityResponse_AdAccountNotFound,
        DisconnectAccountUnprocessableEntityResponse_ConsistencyTimeout as DisconnectAccountUnprocessableEntityResponse_ConsistencyTimeout,
        DisconnectAccountUnprocessableEntityResponse_CommandIdReused as DisconnectAccountUnprocessableEntityResponse_CommandIdReused,
        DisconnectAccountUnprocessableEntityResponseData as DisconnectAccountUnprocessableEntityResponseData,
    )
    from .propose_change_unprocessable_entity_response import (
        ProposeChangeUnprocessableEntityResponse as ProposeChangeUnprocessableEntityResponse,
        ProposeChangeUnprocessableEntityResponse_ProposalAlreadyExists as ProposeChangeUnprocessableEntityResponse_ProposalAlreadyExists,
        ProposeChangeUnprocessableEntityResponse_ConsistencyTimeout as ProposeChangeUnprocessableEntityResponse_ConsistencyTimeout,
        ProposeChangeUnprocessableEntityResponse_CommandIdReused as ProposeChangeUnprocessableEntityResponse_CommandIdReused,
        ProposeChangeUnprocessableEntityResponseData as ProposeChangeUnprocessableEntityResponseData,
    )
    from .reject_change_forbidden_response import (
        RejectChangeForbiddenResponse as RejectChangeForbiddenResponse,
        RejectChangeForbiddenResponse_Forbidden as RejectChangeForbiddenResponse_Forbidden,
        RejectChangeForbiddenResponse_HumanSessionRequired as RejectChangeForbiddenResponse_HumanSessionRequired,
        RejectChangeForbiddenResponseData as RejectChangeForbiddenResponseData,
    )
    from .reject_change_unprocessable_entity_response import (
        RejectChangeUnprocessableEntityResponse as RejectChangeUnprocessableEntityResponse,
        RejectChangeUnprocessableEntityResponse_ProposalNotFound as RejectChangeUnprocessableEntityResponse_ProposalNotFound,
        RejectChangeUnprocessableEntityResponse_ProposalNotPending as RejectChangeUnprocessableEntityResponse_ProposalNotPending,
        RejectChangeUnprocessableEntityResponse_ConsistencyTimeout as RejectChangeUnprocessableEntityResponse_ConsistencyTimeout,
        RejectChangeUnprocessableEntityResponse_CommandIdReused as RejectChangeUnprocessableEntityResponse_CommandIdReused,
        RejectChangeUnprocessableEntityResponseData as RejectChangeUnprocessableEntityResponseData,
    )
    from .rollback_change_forbidden_response import (
        RollbackChangeForbiddenResponse as RollbackChangeForbiddenResponse,
        RollbackChangeForbiddenResponse_Forbidden as RollbackChangeForbiddenResponse_Forbidden,
        RollbackChangeForbiddenResponse_HumanSessionRequired as RollbackChangeForbiddenResponse_HumanSessionRequired,
        RollbackChangeForbiddenResponseData as RollbackChangeForbiddenResponseData,
    )
    from .rollback_change_unprocessable_entity_response import (
        RollbackChangeUnprocessableEntityResponse as RollbackChangeUnprocessableEntityResponse,
        RollbackChangeUnprocessableEntityResponse_ProposalNotFound as RollbackChangeUnprocessableEntityResponse_ProposalNotFound,
        RollbackChangeUnprocessableEntityResponse_ProposalNotVerified as RollbackChangeUnprocessableEntityResponse_ProposalNotVerified,
        RollbackChangeUnprocessableEntityResponse_ConsistencyTimeout as RollbackChangeUnprocessableEntityResponse_ConsistencyTimeout,
        RollbackChangeUnprocessableEntityResponse_CommandIdReused as RollbackChangeUnprocessableEntityResponse_CommandIdReused,
        RollbackChangeUnprocessableEntityResponseData as RollbackChangeUnprocessableEntityResponseData,
    )
    from .cancel_unprocessable_entity_response import (
        CancelUnprocessableEntityResponse as CancelUnprocessableEntityResponse,
        CancelUnprocessableEntityResponse_PostNotFound as CancelUnprocessableEntityResponse_PostNotFound,
        CancelUnprocessableEntityResponse_ConsistencyTimeout as CancelUnprocessableEntityResponse_ConsistencyTimeout,
        CancelUnprocessableEntityResponse_CommandIdReused as CancelUnprocessableEntityResponse_CommandIdReused,
        CancelUnprocessableEntityResponseData as CancelUnprocessableEntityResponseData,
    )
    from .posts_create_unprocessable_entity_response import (
        PostsCreateUnprocessableEntityResponse as PostsCreateUnprocessableEntityResponse,
        PostsCreateUnprocessableEntityResponse_PostAlreadyExists as PostsCreateUnprocessableEntityResponse_PostAlreadyExists,
        PostsCreateUnprocessableEntityResponse_EmptyPostParts as PostsCreateUnprocessableEntityResponse_EmptyPostParts,
        PostsCreateUnprocessableEntityResponse_EmptyPostTargets as PostsCreateUnprocessableEntityResponse_EmptyPostTargets,
        PostsCreateUnprocessableEntityResponse_ConsistencyTimeout as PostsCreateUnprocessableEntityResponse_ConsistencyTimeout,
        PostsCreateUnprocessableEntityResponse_CommandIdReused as PostsCreateUnprocessableEntityResponse_CommandIdReused,
        PostsCreateUnprocessableEntityResponseData as PostsCreateUnprocessableEntityResponseData,
    )
    from .review_forbidden_response import (
        ReviewForbiddenResponse as ReviewForbiddenResponse,
        ReviewForbiddenResponse_Forbidden as ReviewForbiddenResponse_Forbidden,
        ReviewForbiddenResponse_HumanSessionRequired as ReviewForbiddenResponse_HumanSessionRequired,
        ReviewForbiddenResponseData as ReviewForbiddenResponseData,
    )
    from .review_unprocessable_entity_response import (
        ReviewUnprocessableEntityResponse as ReviewUnprocessableEntityResponse,
        ReviewUnprocessableEntityResponse_PostNotFound as ReviewUnprocessableEntityResponse_PostNotFound,
        ReviewUnprocessableEntityResponse_PostNotEditable as ReviewUnprocessableEntityResponse_PostNotEditable,
        ReviewUnprocessableEntityResponse_ConsistencyTimeout as ReviewUnprocessableEntityResponse_ConsistencyTimeout,
        ReviewUnprocessableEntityResponse_CommandIdReused as ReviewUnprocessableEntityResponse_CommandIdReused,
        ReviewUnprocessableEntityResponseData as ReviewUnprocessableEntityResponseData,
    )
    from .schedule_forbidden_response import (
        ScheduleForbiddenResponse as ScheduleForbiddenResponse,
        ScheduleForbiddenResponse_Forbidden as ScheduleForbiddenResponse_Forbidden,
        ScheduleForbiddenResponse_HumanSessionRequired as ScheduleForbiddenResponse_HumanSessionRequired,
        ScheduleForbiddenResponseData as ScheduleForbiddenResponseData,
    )
    from .schedule_unprocessable_entity_response import (
        ScheduleUnprocessableEntityResponse as ScheduleUnprocessableEntityResponse,
        ScheduleUnprocessableEntityResponse_PostNotFound as ScheduleUnprocessableEntityResponse_PostNotFound,
        ScheduleUnprocessableEntityResponse_PostCannotSchedule as ScheduleUnprocessableEntityResponse_PostCannotSchedule,
        ScheduleUnprocessableEntityResponse_ConsistencyTimeout as ScheduleUnprocessableEntityResponse_ConsistencyTimeout,
        ScheduleUnprocessableEntityResponse_CommandIdReused as ScheduleUnprocessableEntityResponse_CommandIdReused,
        ScheduleUnprocessableEntityResponseData as ScheduleUnprocessableEntityResponseData,
    )
    from .submit_for_review_unprocessable_entity_response import (
        SubmitForReviewUnprocessableEntityResponse as SubmitForReviewUnprocessableEntityResponse,
        SubmitForReviewUnprocessableEntityResponse_PostNotFound as SubmitForReviewUnprocessableEntityResponse_PostNotFound,
        SubmitForReviewUnprocessableEntityResponse_PostNotEditable as SubmitForReviewUnprocessableEntityResponse_PostNotEditable,
        SubmitForReviewUnprocessableEntityResponse_ConsistencyTimeout as SubmitForReviewUnprocessableEntityResponse_ConsistencyTimeout,
        SubmitForReviewUnprocessableEntityResponse_CommandIdReused as SubmitForReviewUnprocessableEntityResponse_CommandIdReused,
        SubmitForReviewUnprocessableEntityResponseData as SubmitForReviewUnprocessableEntityResponseData,
    )
    from .update_unprocessable_entity_response import (
        UpdateUnprocessableEntityResponse as UpdateUnprocessableEntityResponse,
        UpdateUnprocessableEntityResponse_PostNotFound as UpdateUnprocessableEntityResponse_PostNotFound,
        UpdateUnprocessableEntityResponse_PostNotEditable as UpdateUnprocessableEntityResponse_PostNotEditable,
        UpdateUnprocessableEntityResponse_EmptyPostParts as UpdateUnprocessableEntityResponse_EmptyPostParts,
        UpdateUnprocessableEntityResponse_EmptyPostTargets as UpdateUnprocessableEntityResponse_EmptyPostTargets,
        UpdateUnprocessableEntityResponse_ConsistencyTimeout as UpdateUnprocessableEntityResponse_ConsistencyTimeout,
        UpdateUnprocessableEntityResponse_CommandIdReused as UpdateUnprocessableEntityResponse_CommandIdReused,
        UpdateUnprocessableEntityResponseData as UpdateUnprocessableEntityResponseData,
    )
    from .cancel_subscription_forbidden_response import (
        CancelSubscriptionForbiddenResponse as CancelSubscriptionForbiddenResponse,
        CancelSubscriptionForbiddenResponse_Forbidden as CancelSubscriptionForbiddenResponse_Forbidden,
        CancelSubscriptionForbiddenResponse_HumanSessionRequired as CancelSubscriptionForbiddenResponse_HumanSessionRequired,
        CancelSubscriptionForbiddenResponseData as CancelSubscriptionForbiddenResponseData,
    )
    from .cancel_subscription_unprocessable_entity_response import (
        CancelSubscriptionUnprocessableEntityResponse as CancelSubscriptionUnprocessableEntityResponse,
        CancelSubscriptionUnprocessableEntityResponse_BillingNotActive as CancelSubscriptionUnprocessableEntityResponse_BillingNotActive,
        CancelSubscriptionUnprocessableEntityResponse_ConsistencyTimeout as CancelSubscriptionUnprocessableEntityResponse_ConsistencyTimeout,
        CancelSubscriptionUnprocessableEntityResponse_CommandIdReused as CancelSubscriptionUnprocessableEntityResponse_CommandIdReused,
        CancelSubscriptionUnprocessableEntityResponseData as CancelSubscriptionUnprocessableEntityResponseData,
    )
    from .configure_x_guardrail_forbidden_response import (
        ConfigureXGuardrailForbiddenResponse as ConfigureXGuardrailForbiddenResponse,
        ConfigureXGuardrailForbiddenResponse_Forbidden as ConfigureXGuardrailForbiddenResponse_Forbidden,
        ConfigureXGuardrailForbiddenResponse_HumanSessionRequired as ConfigureXGuardrailForbiddenResponse_HumanSessionRequired,
        ConfigureXGuardrailForbiddenResponseData as ConfigureXGuardrailForbiddenResponseData,
    )
    from .configure_x_guardrail_unprocessable_entity_response import (
        ConfigureXGuardrailUnprocessableEntityResponse as ConfigureXGuardrailUnprocessableEntityResponse,
        ConfigureXGuardrailUnprocessableEntityResponse_BillingNotActive as ConfigureXGuardrailUnprocessableEntityResponse_BillingNotActive,
        ConfigureXGuardrailUnprocessableEntityResponse_ConsistencyTimeout as ConfigureXGuardrailUnprocessableEntityResponse_ConsistencyTimeout,
        ConfigureXGuardrailUnprocessableEntityResponse_CommandIdReused as ConfigureXGuardrailUnprocessableEntityResponse_CommandIdReused,
        ConfigureXGuardrailUnprocessableEntityResponseData as ConfigureXGuardrailUnprocessableEntityResponseData,
    )
    from .remove_payment_method_forbidden_response import (
        RemovePaymentMethodForbiddenResponse as RemovePaymentMethodForbiddenResponse,
        RemovePaymentMethodForbiddenResponse_Forbidden as RemovePaymentMethodForbiddenResponse_Forbidden,
        RemovePaymentMethodForbiddenResponse_HumanSessionRequired as RemovePaymentMethodForbiddenResponse_HumanSessionRequired,
        RemovePaymentMethodForbiddenResponseData as RemovePaymentMethodForbiddenResponseData,
    )
    from .remove_payment_method_unprocessable_entity_response import (
        RemovePaymentMethodUnprocessableEntityResponse as RemovePaymentMethodUnprocessableEntityResponse,
        RemovePaymentMethodUnprocessableEntityResponse_BillingNotActive as RemovePaymentMethodUnprocessableEntityResponse_BillingNotActive,
        RemovePaymentMethodUnprocessableEntityResponse_ActiveSubscriptionBlocksCardRemoval as RemovePaymentMethodUnprocessableEntityResponse_ActiveSubscriptionBlocksCardRemoval,
        RemovePaymentMethodUnprocessableEntityResponse_ConsistencyTimeout as RemovePaymentMethodUnprocessableEntityResponse_ConsistencyTimeout,
        RemovePaymentMethodUnprocessableEntityResponse_CommandIdReused as RemovePaymentMethodUnprocessableEntityResponse_CommandIdReused,
        RemovePaymentMethodUnprocessableEntityResponseData as RemovePaymentMethodUnprocessableEntityResponseData,
    )
    from .configure_slots_unprocessable_entity_response import (
        ConfigureSlotsUnprocessableEntityResponse as ConfigureSlotsUnprocessableEntityResponse,
        ConfigureSlotsUnprocessableEntityResponse_ConsistencyTimeout as ConfigureSlotsUnprocessableEntityResponse_ConsistencyTimeout,
        ConfigureSlotsUnprocessableEntityResponse_CommandIdReused as ConfigureSlotsUnprocessableEntityResponse_CommandIdReused,
        ConfigureSlotsUnprocessableEntityResponseData as ConfigureSlotsUnprocessableEntityResponseData,
    )
    from .connect_forbidden_response import (
        ConnectForbiddenResponse as ConnectForbiddenResponse,
        ConnectForbiddenResponse_Forbidden as ConnectForbiddenResponse_Forbidden,
        ConnectForbiddenResponse_HumanSessionRequired as ConnectForbiddenResponse_HumanSessionRequired,
        ConnectForbiddenResponseData as ConnectForbiddenResponseData,
    )
    from .connect_unprocessable_entity_response import (
        ConnectUnprocessableEntityResponse as ConnectUnprocessableEntityResponse,
        ConnectUnprocessableEntityResponse_ConsistencyTimeout as ConnectUnprocessableEntityResponse_ConsistencyTimeout,
        ConnectUnprocessableEntityResponse_CommandIdReused as ConnectUnprocessableEntityResponse_CommandIdReused,
        ConnectUnprocessableEntityResponseData as ConnectUnprocessableEntityResponseData,
    )
    from .create_connect_link_forbidden_response import (
        CreateConnectLinkForbiddenResponse as CreateConnectLinkForbiddenResponse,
        CreateConnectLinkForbiddenResponse_Forbidden as CreateConnectLinkForbiddenResponse_Forbidden,
        CreateConnectLinkForbiddenResponse_HumanSessionRequired as CreateConnectLinkForbiddenResponse_HumanSessionRequired,
        CreateConnectLinkForbiddenResponseData as CreateConnectLinkForbiddenResponseData,
    )
    from .create_connect_link_unprocessable_entity_response import (
        CreateConnectLinkUnprocessableEntityResponse as CreateConnectLinkUnprocessableEntityResponse,
        CreateConnectLinkUnprocessableEntityResponse_ConnectLinkAlreadyExists as CreateConnectLinkUnprocessableEntityResponse_ConnectLinkAlreadyExists,
        CreateConnectLinkUnprocessableEntityResponse_ConsistencyTimeout as CreateConnectLinkUnprocessableEntityResponse_ConsistencyTimeout,
        CreateConnectLinkUnprocessableEntityResponse_CommandIdReused as CreateConnectLinkUnprocessableEntityResponse_CommandIdReused,
        CreateConnectLinkUnprocessableEntityResponseData as CreateConnectLinkUnprocessableEntityResponseData,
    )
    from .disconnect_forbidden_response import (
        DisconnectForbiddenResponse as DisconnectForbiddenResponse,
        DisconnectForbiddenResponse_Forbidden as DisconnectForbiddenResponse_Forbidden,
        DisconnectForbiddenResponse_HumanSessionRequired as DisconnectForbiddenResponse_HumanSessionRequired,
        DisconnectForbiddenResponseData as DisconnectForbiddenResponseData,
    )
    from .disconnect_unprocessable_entity_response import (
        DisconnectUnprocessableEntityResponse as DisconnectUnprocessableEntityResponse,
        DisconnectUnprocessableEntityResponse_ConnectionNotFound as DisconnectUnprocessableEntityResponse_ConnectionNotFound,
        DisconnectUnprocessableEntityResponse_ConsistencyTimeout as DisconnectUnprocessableEntityResponse_ConsistencyTimeout,
        DisconnectUnprocessableEntityResponse_CommandIdReused as DisconnectUnprocessableEntityResponse_CommandIdReused,
        DisconnectUnprocessableEntityResponseData as DisconnectUnprocessableEntityResponseData,
    )
    from .revoke_connect_link_forbidden_response import (
        RevokeConnectLinkForbiddenResponse as RevokeConnectLinkForbiddenResponse,
        RevokeConnectLinkForbiddenResponse_Forbidden as RevokeConnectLinkForbiddenResponse_Forbidden,
        RevokeConnectLinkForbiddenResponse_HumanSessionRequired as RevokeConnectLinkForbiddenResponse_HumanSessionRequired,
        RevokeConnectLinkForbiddenResponseData as RevokeConnectLinkForbiddenResponseData,
    )
    from .revoke_connect_link_unprocessable_entity_response import (
        RevokeConnectLinkUnprocessableEntityResponse as RevokeConnectLinkUnprocessableEntityResponse,
        RevokeConnectLinkUnprocessableEntityResponse_ConnectLinkNotFound as RevokeConnectLinkUnprocessableEntityResponse_ConnectLinkNotFound,
        RevokeConnectLinkUnprocessableEntityResponse_ConsistencyTimeout as RevokeConnectLinkUnprocessableEntityResponse_ConsistencyTimeout,
        RevokeConnectLinkUnprocessableEntityResponse_CommandIdReused as RevokeConnectLinkUnprocessableEntityResponse_CommandIdReused,
        RevokeConnectLinkUnprocessableEntityResponseData as RevokeConnectLinkUnprocessableEntityResponseData,
    )
    from .set_x_analytics_opt_in_forbidden_response import (
        SetXAnalyticsOptInForbiddenResponse as SetXAnalyticsOptInForbiddenResponse,
        SetXAnalyticsOptInForbiddenResponse_Forbidden as SetXAnalyticsOptInForbiddenResponse_Forbidden,
        SetXAnalyticsOptInForbiddenResponse_HumanSessionRequired as SetXAnalyticsOptInForbiddenResponse_HumanSessionRequired,
        SetXAnalyticsOptInForbiddenResponseData as SetXAnalyticsOptInForbiddenResponseData,
    )
    from .set_x_analytics_opt_in_unprocessable_entity_response import (
        SetXAnalyticsOptInUnprocessableEntityResponse as SetXAnalyticsOptInUnprocessableEntityResponse,
        SetXAnalyticsOptInUnprocessableEntityResponse_ConnectionNotFound as SetXAnalyticsOptInUnprocessableEntityResponse_ConnectionNotFound,
        SetXAnalyticsOptInUnprocessableEntityResponse_ConnectionDisconnected as SetXAnalyticsOptInUnprocessableEntityResponse_ConnectionDisconnected,
        SetXAnalyticsOptInUnprocessableEntityResponse_XPlatformOnly as SetXAnalyticsOptInUnprocessableEntityResponse_XPlatformOnly,
        SetXAnalyticsOptInUnprocessableEntityResponse_ConsistencyTimeout as SetXAnalyticsOptInUnprocessableEntityResponse_ConsistencyTimeout,
        SetXAnalyticsOptInUnprocessableEntityResponse_CommandIdReused as SetXAnalyticsOptInUnprocessableEntityResponse_CommandIdReused,
        SetXAnalyticsOptInUnprocessableEntityResponseData as SetXAnalyticsOptInUnprocessableEntityResponseData,
    )
    from .create_batch_unprocessable_entity_response import (
        CreateBatchUnprocessableEntityResponse as CreateBatchUnprocessableEntityResponse,
        CreateBatchUnprocessableEntityResponse_ReviewBatchAlreadyExists as CreateBatchUnprocessableEntityResponse_ReviewBatchAlreadyExists,
        CreateBatchUnprocessableEntityResponse_ReviewBatchEmpty as CreateBatchUnprocessableEntityResponse_ReviewBatchEmpty,
        CreateBatchUnprocessableEntityResponse_ConsistencyTimeout as CreateBatchUnprocessableEntityResponse_ConsistencyTimeout,
        CreateBatchUnprocessableEntityResponse_CommandIdReused as CreateBatchUnprocessableEntityResponse_CommandIdReused,
        CreateBatchUnprocessableEntityResponseData as CreateBatchUnprocessableEntityResponseData,
    )
    from .record_decision_unprocessable_entity_response import (
        RecordDecisionUnprocessableEntityResponse as RecordDecisionUnprocessableEntityResponse,
        RecordDecisionUnprocessableEntityResponse_ReviewBatchNotFound as RecordDecisionUnprocessableEntityResponse_ReviewBatchNotFound,
        RecordDecisionUnprocessableEntityResponse_ReviewBatchClosed as RecordDecisionUnprocessableEntityResponse_ReviewBatchClosed,
        RecordDecisionUnprocessableEntityResponse_ReviewBatchExpired as RecordDecisionUnprocessableEntityResponse_ReviewBatchExpired,
        RecordDecisionUnprocessableEntityResponse_InvalidReviewToken as RecordDecisionUnprocessableEntityResponse_InvalidReviewToken,
        RecordDecisionUnprocessableEntityResponse_PostNotInReviewBatch as RecordDecisionUnprocessableEntityResponse_PostNotInReviewBatch,
        RecordDecisionUnprocessableEntityResponse_ConsistencyTimeout as RecordDecisionUnprocessableEntityResponse_ConsistencyTimeout,
        RecordDecisionUnprocessableEntityResponse_CommandIdReused as RecordDecisionUnprocessableEntityResponse_CommandIdReused,
        RecordDecisionUnprocessableEntityResponseData as RecordDecisionUnprocessableEntityResponseData,
    )
    from .revoke_batch_unprocessable_entity_response import (
        RevokeBatchUnprocessableEntityResponse as RevokeBatchUnprocessableEntityResponse,
        RevokeBatchUnprocessableEntityResponse_ReviewBatchNotFound as RevokeBatchUnprocessableEntityResponse_ReviewBatchNotFound,
        RevokeBatchUnprocessableEntityResponse_ConsistencyTimeout as RevokeBatchUnprocessableEntityResponse_ConsistencyTimeout,
        RevokeBatchUnprocessableEntityResponse_CommandIdReused as RevokeBatchUnprocessableEntityResponse_CommandIdReused,
        RevokeBatchUnprocessableEntityResponseData as RevokeBatchUnprocessableEntityResponseData,
    )
    from .delete_unprocessable_entity_response import (
        DeleteUnprocessableEntityResponse as DeleteUnprocessableEntityResponse,
        DeleteUnprocessableEntityResponse_MediaNotFound as DeleteUnprocessableEntityResponse_MediaNotFound,
        DeleteUnprocessableEntityResponse_ConsistencyTimeout as DeleteUnprocessableEntityResponse_ConsistencyTimeout,
        DeleteUnprocessableEntityResponse_CommandIdReused as DeleteUnprocessableEntityResponse_CommandIdReused,
        DeleteUnprocessableEntityResponseData as DeleteUnprocessableEntityResponseData,
    )
    from .mark_ready_unprocessable_entity_response import (
        MarkReadyUnprocessableEntityResponse as MarkReadyUnprocessableEntityResponse,
        MarkReadyUnprocessableEntityResponse_MediaNotFound as MarkReadyUnprocessableEntityResponse_MediaNotFound,
        MarkReadyUnprocessableEntityResponse_MediaAlreadyDeleted as MarkReadyUnprocessableEntityResponse_MediaAlreadyDeleted,
        MarkReadyUnprocessableEntityResponse_ConsistencyTimeout as MarkReadyUnprocessableEntityResponse_ConsistencyTimeout,
        MarkReadyUnprocessableEntityResponse_CommandIdReused as MarkReadyUnprocessableEntityResponse_CommandIdReused,
        MarkReadyUnprocessableEntityResponseData as MarkReadyUnprocessableEntityResponseData,
    )
    from .reserve_upload_unprocessable_entity_response import (
        ReserveUploadUnprocessableEntityResponse as ReserveUploadUnprocessableEntityResponse,
        ReserveUploadUnprocessableEntityResponse_MediaAlreadyExists as ReserveUploadUnprocessableEntityResponse_MediaAlreadyExists,
        ReserveUploadUnprocessableEntityResponse_ConsistencyTimeout as ReserveUploadUnprocessableEntityResponse_ConsistencyTimeout,
        ReserveUploadUnprocessableEntityResponse_CommandIdReused as ReserveUploadUnprocessableEntityResponse_CommandIdReused,
        ReserveUploadUnprocessableEntityResponseData as ReserveUploadUnprocessableEntityResponseData,
    )
    from .register_forbidden_response import (
        RegisterForbiddenResponse as RegisterForbiddenResponse,
        RegisterForbiddenResponse_Forbidden as RegisterForbiddenResponse_Forbidden,
        RegisterForbiddenResponse_HumanSessionRequired as RegisterForbiddenResponse_HumanSessionRequired,
        RegisterForbiddenResponseData as RegisterForbiddenResponseData,
    )
    from .register_unprocessable_entity_response import (
        RegisterUnprocessableEntityResponse as RegisterUnprocessableEntityResponse,
        RegisterUnprocessableEntityResponse_WebhookAlreadyExists as RegisterUnprocessableEntityResponse_WebhookAlreadyExists,
        RegisterUnprocessableEntityResponse_EmptyWebhookEvents as RegisterUnprocessableEntityResponse_EmptyWebhookEvents,
        RegisterUnprocessableEntityResponse_ConsistencyTimeout as RegisterUnprocessableEntityResponse_ConsistencyTimeout,
        RegisterUnprocessableEntityResponse_CommandIdReused as RegisterUnprocessableEntityResponse_CommandIdReused,
        RegisterUnprocessableEntityResponseData as RegisterUnprocessableEntityResponseData,
    )
    from .revoke_forbidden_response import (
        RevokeForbiddenResponse as RevokeForbiddenResponse,
        RevokeForbiddenResponse_Forbidden as RevokeForbiddenResponse_Forbidden,
        RevokeForbiddenResponse_HumanSessionRequired as RevokeForbiddenResponse_HumanSessionRequired,
        RevokeForbiddenResponseData as RevokeForbiddenResponseData,
    )
    from .revoke_unprocessable_entity_response import (
        RevokeUnprocessableEntityResponse as RevokeUnprocessableEntityResponse,
        RevokeUnprocessableEntityResponse_WebhookNotFound as RevokeUnprocessableEntityResponse_WebhookNotFound,
        RevokeUnprocessableEntityResponse_ConsistencyTimeout as RevokeUnprocessableEntityResponse_ConsistencyTimeout,
        RevokeUnprocessableEntityResponse_CommandIdReused as RevokeUnprocessableEntityResponse_CommandIdReused,
        RevokeUnprocessableEntityResponseData as RevokeUnprocessableEntityResponseData,
    )
    from .workspace_not_active_encoded import (
        WorkspaceNotActiveEncoded as WorkspaceNotActiveEncoded,
        WorkspaceNotActiveEncodedTag as WorkspaceNotActiveEncodedTag,
    )
    from .invitation_not_found_encoded import (
        InvitationNotFoundEncoded as InvitationNotFoundEncoded,
        InvitationNotFoundEncodedTag as InvitationNotFoundEncodedTag,
    )
    from .member_already_exists_encoded import (
        MemberAlreadyExistsEncoded as MemberAlreadyExistsEncoded,
        MemberAlreadyExistsEncodedTag as MemberAlreadyExistsEncodedTag,
    )
    from .member_not_found_encoded import (
        MemberNotFoundEncoded as MemberNotFoundEncoded,
        MemberNotFoundEncodedTag as MemberNotFoundEncodedTag,
    )
    from .last_owner_required_encoded import (
        LastOwnerRequiredEncoded as LastOwnerRequiredEncoded,
        LastOwnerRequiredEncodedTag as LastOwnerRequiredEncodedTag,
    )
    from .workspace_already_exists_encoded import (
        WorkspaceAlreadyExistsEncoded as WorkspaceAlreadyExistsEncoded,
        WorkspaceAlreadyExistsEncodedTag as WorkspaceAlreadyExistsEncodedTag,
    )
    from .api_key_already_exists_encoded import (
        ApiKeyAlreadyExistsEncoded as ApiKeyAlreadyExistsEncoded,
        ApiKeyAlreadyExistsEncodedTag as ApiKeyAlreadyExistsEncodedTag,
    )
    from .empty_key_scopes_encoded import (
        EmptyKeyScopesEncoded as EmptyKeyScopesEncoded,
        EmptyKeyScopesEncodedTag as EmptyKeyScopesEncodedTag,
    )
    from .api_key_not_found_encoded import (
        ApiKeyNotFoundEncoded as ApiKeyNotFoundEncoded,
        ApiKeyNotFoundEncodedTag as ApiKeyNotFoundEncodedTag,
    )
    from .api_error_code import ApiErrorCode as ApiErrorCode
    from .ad_account_not_found_encoded import (
        AdAccountNotFoundEncoded as AdAccountNotFoundEncoded,
        AdAccountNotFoundEncodedTag as AdAccountNotFoundEncodedTag,
    )
    from .proposal_not_found_encoded import (
        ProposalNotFoundEncoded as ProposalNotFoundEncoded,
        ProposalNotFoundEncodedTag as ProposalNotFoundEncodedTag,
    )
    from .proposal_not_pending_encoded import (
        ProposalNotPendingEncoded as ProposalNotPendingEncoded,
        ProposalNotPendingEncodedTag as ProposalNotPendingEncodedTag,
    )
    from .ad_account_not_approved_for_writes_encoded import (
        AdAccountNotApprovedForWritesEncoded as AdAccountNotApprovedForWritesEncoded,
        AdAccountNotApprovedForWritesEncodedTag as AdAccountNotApprovedForWritesEncodedTag,
    )
    from .ad_account_currency_unknown_encoded import (
        AdAccountCurrencyUnknownEncoded as AdAccountCurrencyUnknownEncoded,
        AdAccountCurrencyUnknownEncodedTag as AdAccountCurrencyUnknownEncodedTag,
    )
    from .ad_spend_ceiling_exceeded_encoded import (
        AdSpendCeilingExceededEncoded as AdSpendCeilingExceededEncoded,
        AdSpendCeilingExceededEncodedTag as AdSpendCeilingExceededEncodedTag,
    )
    from .ad_account_disconnected_error_encoded import (
        AdAccountDisconnectedErrorEncoded as AdAccountDisconnectedErrorEncoded,
        AdAccountDisconnectedErrorEncodedTag as AdAccountDisconnectedErrorEncodedTag,
    )
    from .invalid_spend_ceiling_encoded import (
        InvalidSpendCeilingEncoded as InvalidSpendCeilingEncoded,
        InvalidSpendCeilingEncodedTag as InvalidSpendCeilingEncodedTag,
    )
    from .proposal_already_exists_encoded import (
        ProposalAlreadyExistsEncoded as ProposalAlreadyExistsEncoded,
        ProposalAlreadyExistsEncodedTag as ProposalAlreadyExistsEncodedTag,
    )
    from .proposal_not_verified_encoded import (
        ProposalNotVerifiedEncoded as ProposalNotVerifiedEncoded,
        ProposalNotVerifiedEncodedTag as ProposalNotVerifiedEncodedTag,
    )
    from .post_already_exists_encoded import (
        PostAlreadyExistsEncoded as PostAlreadyExistsEncoded,
        PostAlreadyExistsEncodedTag as PostAlreadyExistsEncodedTag,
    )
    from .post_cannot_schedule_encoded import (
        PostCannotScheduleEncoded as PostCannotScheduleEncoded,
        PostCannotScheduleEncodedTag as PostCannotScheduleEncodedTag,
    )
    from .billing_not_active_encoded import (
        BillingNotActiveEncoded as BillingNotActiveEncoded,
        BillingNotActiveEncodedTag as BillingNotActiveEncodedTag,
    )
    from .active_subscription_blocks_card_removal_encoded import (
        ActiveSubscriptionBlocksCardRemovalEncoded as ActiveSubscriptionBlocksCardRemovalEncoded,
        ActiveSubscriptionBlocksCardRemovalEncodedTag as ActiveSubscriptionBlocksCardRemovalEncodedTag,
    )
    from .connect_link_already_exists_encoded import (
        ConnectLinkAlreadyExistsEncoded as ConnectLinkAlreadyExistsEncoded,
        ConnectLinkAlreadyExistsEncodedTag as ConnectLinkAlreadyExistsEncodedTag,
    )
    from .connection_not_found_encoded import (
        ConnectionNotFoundEncoded as ConnectionNotFoundEncoded,
        ConnectionNotFoundEncodedTag as ConnectionNotFoundEncodedTag,
    )
    from .connect_link_not_found_encoded import (
        ConnectLinkNotFoundEncoded as ConnectLinkNotFoundEncoded,
        ConnectLinkNotFoundEncodedTag as ConnectLinkNotFoundEncodedTag,
    )
    from .connection_disconnected_encoded import (
        ConnectionDisconnectedEncoded as ConnectionDisconnectedEncoded,
        ConnectionDisconnectedEncodedTag as ConnectionDisconnectedEncodedTag,
    )
    from .x_platform_only_encoded import (
        XPlatformOnlyEncoded as XPlatformOnlyEncoded,
        XPlatformOnlyEncodedTag as XPlatformOnlyEncodedTag,
    )
    from .review_batch_already_exists_encoded import (
        ReviewBatchAlreadyExistsEncoded as ReviewBatchAlreadyExistsEncoded,
        ReviewBatchAlreadyExistsEncodedTag as ReviewBatchAlreadyExistsEncodedTag,
    )
    from .review_batch_empty_encoded import (
        ReviewBatchEmptyEncoded as ReviewBatchEmptyEncoded,
        ReviewBatchEmptyEncodedTag as ReviewBatchEmptyEncodedTag,
    )
    from .review_batch_not_found_encoded import (
        ReviewBatchNotFoundEncoded as ReviewBatchNotFoundEncoded,
        ReviewBatchNotFoundEncodedTag as ReviewBatchNotFoundEncodedTag,
    )
    from .review_batch_closed_encoded import (
        ReviewBatchClosedEncoded as ReviewBatchClosedEncoded,
        ReviewBatchClosedEncodedTag as ReviewBatchClosedEncodedTag,
    )
    from .review_batch_expired_encoded import (
        ReviewBatchExpiredEncoded as ReviewBatchExpiredEncoded,
        ReviewBatchExpiredEncodedTag as ReviewBatchExpiredEncodedTag,
    )
    from .invalid_review_token_encoded import (
        InvalidReviewTokenEncoded as InvalidReviewTokenEncoded,
        InvalidReviewTokenEncodedTag as InvalidReviewTokenEncodedTag,
    )
    from .post_not_in_review_batch_encoded import (
        PostNotInReviewBatchEncoded as PostNotInReviewBatchEncoded,
        PostNotInReviewBatchEncodedTag as PostNotInReviewBatchEncodedTag,
    )
    from .media_not_found_encoded import (
        MediaNotFoundEncoded as MediaNotFoundEncoded,
        MediaNotFoundEncodedTag as MediaNotFoundEncodedTag,
    )
    from .media_already_deleted_encoded import (
        MediaAlreadyDeletedEncoded as MediaAlreadyDeletedEncoded,
        MediaAlreadyDeletedEncodedTag as MediaAlreadyDeletedEncodedTag,
    )
    from .media_already_exists_encoded import (
        MediaAlreadyExistsEncoded as MediaAlreadyExistsEncoded,
        MediaAlreadyExistsEncodedTag as MediaAlreadyExistsEncodedTag,
    )
    from .webhook_already_exists_encoded import (
        WebhookAlreadyExistsEncoded as WebhookAlreadyExistsEncoded,
        WebhookAlreadyExistsEncodedTag as WebhookAlreadyExistsEncodedTag,
    )
    from .empty_webhook_events_encoded import (
        EmptyWebhookEventsEncoded as EmptyWebhookEventsEncoded,
        EmptyWebhookEventsEncodedTag as EmptyWebhookEventsEncodedTag,
    )
    from .webhook_not_found_encoded import (
        WebhookNotFoundEncoded as WebhookNotFoundEncoded,
        WebhookNotFoundEncodedTag as WebhookNotFoundEncodedTag,
    )
    from .iso4217_currency import Iso4217Currency as Iso4217Currency


# Names a model annotation can mention besides a model class. Pydantic re-evaluates an INHERITED
# annotation that needs a forward ref in the SUBCLASS's module, not the base's, so a fernMode
# `<Union>_<Variant>` subclass of a model declaring ``children: List[AstNodeInput]`` looks for
# ``List`` in the union's module -- which has no reason to import it. Supplying them through the
# rebuild namespace covers every such name at once. Module globals are layered on top, so a schema
# that happens to be named ``Field`` still wins.
_BUILTIN_NAMESPACE = {
    "typing": typing,
    "Annotated": typing.Annotated,
    "Any": typing.Any,
    "Dict": typing.Dict,
    "List": typing.List,
    "Literal": typing.Literal,
    "Optional": typing.Optional,
    "Union": typing.Union,
    "Field": pydantic.Field,
    "TypeAdapter": pydantic.TypeAdapter,
    "UniqueItems": _base_model.UniqueItems,
}

_MODEL_TO_MODULE = {
    "AcceptInvitationRequest": "accept_invitation_request",
    "CommandReceipt": "command_receipt",
    "ChangeMemberRoleRequest": "change_member_role_request",
    "CreateWorkspaceRequest": "create_workspace_request",
    "CreateWorkspaceResponse": "create_workspace_response",
    "CreateWorkspaceResponseReply": "create_workspace_response",
    "EraseWorkspaceRequest": "erase_workspace_request",
    "InviteMemberRequest": "invite_member_request",
    "IssueApiKeyRequest": "issue_api_key_request",
    "IssueApiKeyResponse": "issue_api_key_response",
    "IssueApiKeyResponseReply": "issue_api_key_response",
    "RemoveMemberRequest": "remove_member_request",
    "RenameWorkspaceRequest": "rename_workspace_request",
    "RevokeApiKeyRequest": "revoke_api_key_request",
    "RevokeInvitationRequest": "revoke_invitation_request",
    "GetKeysWorkspacesResponse": "get_keys_workspaces_response",
    "GetKeysWorkspacesResponseApiKeysValue": "get_keys_workspaces_response",
    "GetKeysWorkspacesResponseOauthClientsValue": "get_keys_workspaces_response",
    "GetMembersWorkspacesResponse": "get_members_workspaces_response",
    "GetMembersWorkspacesResponseInvitationsValue": "get_members_workspaces_response",
    "ProposeChangeSheetRequest": "propose_change_sheet_request",
    "ProposeChangeSheetAdsResponse": "propose_change_sheet_ads_response",
    "GetChangeSheetAdsResponse": "get_change_sheet_ads_response",
    "ApproveAdChangeRequest": "approve_ad_change_request",
    "ConfigureAdAccountWritesRequest": "configure_ad_account_writes_request",
    "ConnectAdAccountRequest": "connect_ad_account_request",
    "ConnectAdAccountResponse": "connect_ad_account_response",
    "ConnectAdAccountResponseReply": "connect_ad_account_response",
    "DisconnectAdAccountRequest": "disconnect_ad_account_request",
    "ProposeAdChangeRequest": "propose_ad_change_request",
    "ProposeAdChangeResponse": "propose_ad_change_response",
    "ProposeAdChangeResponseReply": "propose_ad_change_response",
    "RejectAdChangeRequest": "reject_ad_change_request",
    "RollbackAdChangeRequest": "rollback_ad_change_request",
    "GetAdsResponse": "get_ads_response",
    "GetAdsResponseAccountsValue": "get_ads_response",
    "GetAdsResponseProposalsValue": "get_ads_response",
    "WatchAdsResponse": "watch_ads_response",
    "OrganicAccountsAnalyticsResponse": "organic_accounts_analytics_response",
    "OrganicAccountsAnalyticsResponseStrictSeparationInvariant": "organic_accounts_analytics_response",
    "PaidAdsAnalyticsResponse": "paid_ads_analytics_response",
    "PaidAdsAnalyticsResponseStrictSeparationInvariant": "paid_ads_analytics_response",
    "GetDeltaAnalyticsResponse": "get_delta_analytics_response",
    "OrganicPostsAnalyticsReadyResponse": "organic_posts_analytics_ready_response",
    "OrganicPostsAnalyticsReadyResponseBackfillPending": "organic_posts_analytics_ready_response",
    "OrganicPostsAnalyticsReadyResponseStrictSeparationInvariant": "organic_posts_analytics_ready_response",
    "AnalyticsBackfillPendingResponse": "analytics_backfill_pending_response",
    "AnalyticsBackfillPendingResponseBackfillPending": "analytics_backfill_pending_response",
    "AnalyticsBackfillPendingResponseStrictSeparationInvariant": "analytics_backfill_pending_response",
    "GetAnalyticsResponse": "get_analytics_response",
    "GetAnalyticsResponseOrganicPostsValue": "get_analytics_response",
    "GetAnalyticsResponseOrganicPostsValueSource": "get_analytics_response",
    "CancelPostRequest": "cancel_post_request",
    "CreatePostRequest": "create_post_request",
    "CreatePostResponse": "create_post_response",
    "CreatePostResponseReply": "create_post_response",
    "RetryTargetPostsResponse": "retry_target_posts_response",
    "ValidatePostRequest": "validate_post_request",
    "ValidatePostRequestPartsItem": "validate_post_request",
    "ValidatePostRequestTargetsItem": "validate_post_request",
    "ValidatePostRequestPartsItemMediaItem": "validate_post_request",
    "ValidatePostsResponse": "validate_posts_response",
    "ReviewPostRequest": "review_post_request",
    "SchedulePostRequest": "schedule_post_request",
    "SubmitPostForReviewRequest": "submit_post_for_review_request",
    "UpdatePostRequest": "update_post_request",
    "GetPostsResponse": "get_posts_response",
    "GetPostsResponsePostsValue": "get_posts_response",
    "GetPostsResponsePostsValuePartsItem": "get_posts_response",
    "GetPostsResponsePostsValueStatus": "get_posts_response",
    "GetPostsResponsePostsValueTargetsItem": "get_posts_response",
    "GetPostsResponsePostsValueTargetsItemOverridePartsItem": "get_posts_response",
    "GetPostsResponsePostsValueTargetsItemStatus": "get_posts_response",
    "WatchPostsResponse": "watch_posts_response",
    "CancelSubscriptionRequest": "cancel_subscription_request",
    "ConfigureXGuardrailRequest": "configure_x_guardrail_request",
    "RemovePaymentMethodRequest": "remove_payment_method_request",
    "GetUsageBillingResponse": "get_usage_billing_response",
    "GetEntitlementsBillingResponse": "get_entitlements_billing_response",
    "CapabilitiesEnvelope": "capabilities_envelope",
    "ConfigureQueueSlotsRequest": "configure_queue_slots_request",
    "GetSlotsQueuesResponse": "get_slots_queues_response",
    "GetSlotsQueuesResponseSlotsItem": "get_slots_queues_response",
    "GetSlotsQueuesResponseSlotsItemTime": "get_slots_queues_response",
    "CreateConnectSessionRequest": "create_connect_session_request",
    "CreateConnectSessionRequestCredentialsMode": "create_connect_session_request",
    "CreateConnectSessionsResponse": "create_connect_sessions_response",
    "GetConnectSessionsResponse": "get_connect_sessions_response",
    "FinalizeConnectSessionRequest": "finalize_connect_session_request",
    "FinalizeConnectSessionsResponse": "finalize_connect_sessions_response",
    "BlueskyAppPasswordConnectRequest": "bluesky_app_password_connect_request",
    "ConnectBlueskyAppPasswordConnectionsResponse": "connect_bluesky_app_password_connections_response",
    "ConnectSocialAccountRequest": "connect_social_account_request",
    "ConnectSocialAccountResponse": "connect_social_account_response",
    "ConnectSocialAccountResponseReply": "connect_social_account_response",
    "CreateConnectLinkRequest": "create_connect_link_request",
    "CreateConnectLinkResponse": "create_connect_link_response",
    "CreateConnectLinkResponseReply": "create_connect_link_response",
    "DisconnectSocialAccountRequest": "disconnect_social_account_request",
    "RevokeConnectLinkRequest": "revoke_connect_link_request",
    "SetXAnalyticsOptInRequest": "set_x_analytics_opt_in_request",
    "GetConnectionsResponse": "get_connections_response",
    "GetConnectionsResponseConnectLinksValue": "get_connections_response",
    "GetConnectionsResponseConnectionsValue": "get_connections_response",
    "GetConnectionsResponseConnectionsValueStatus": "get_connections_response",
    "WatchConnectionsResponse": "watch_connections_response",
    "CreateReviewBatchRequest": "create_review_batch_request",
    "CreateReviewBatchResponse": "create_review_batch_response",
    "CreateReviewBatchResponseReply": "create_review_batch_response",
    "RecordReviewDecisionRequest": "record_review_decision_request",
    "RevokeReviewBatchRequest": "revoke_review_batch_request",
    "GetReviewsResponse": "get_reviews_response",
    "GetReviewsResponseBatchesValue": "get_reviews_response",
    "GetReviewsResponseBatchesValueStatus": "get_reviews_response",
    "DeleteMediaAssetRequest": "delete_media_asset_request",
    "MarkMediaReadyRequest": "mark_media_ready_request",
    "IngestMediaFromUrlRequest": "ingest_media_from_url_request",
    "FromUrlMediaResponse": "from_url_media_response",
    "InitiateMediaUploadRequest": "initiate_media_upload_request",
    "InitiateUploadMediaResponse": "initiate_upload_media_response",
    "AbortUploadMediaResponse": "abort_upload_media_response",
    "CompleteMediaUploadRequest": "complete_media_upload_request",
    "CompleteMediaUploadRequestPartsItem": "complete_media_upload_request",
    "CompleteUploadMediaResponse": "complete_upload_media_response",
    "ResignMediaPartsRequest": "resign_media_parts_request",
    "ResignUploadPartsMediaResponse": "resign_upload_parts_media_response",
    "ResignUploadPartsMediaResponseData": "resign_upload_parts_media_response",
    "ResignUploadPartsMediaResponseDataPartsItem": "resign_upload_parts_media_response",
    "ReserveMediaUploadRequest": "reserve_media_upload_request",
    "ReserveMediaUploadResponse": "reserve_media_upload_response",
    "ReserveMediaUploadResponseReply": "reserve_media_upload_response",
    "ListProfilesResponse": "list_profiles_response",
    "CreateProfileRequest": "create_profile_request",
    "CreateProfilesResponse": "create_profiles_response",
    "GetProfilesResponse": "get_profiles_response",
    "UpsertProfileBody": "upsert_profile_body",
    "UpsertByExternalIdProfilesResponse": "upsert_by_external_id_profiles_response",
    "RegisterWebhookEndpointRequest": "register_webhook_endpoint_request",
    "RegisterWebhookEndpointResponse": "register_webhook_endpoint_response",
    "RegisterWebhookEndpointResponseReply": "register_webhook_endpoint_response",
    "RevokeWebhookEndpointRequest": "revoke_webhook_endpoint_request",
    "ReplayDeliveryWebhooksResponse": "replay_delivery_webhooks_response",
    "SendTestWebhookRequest": "send_test_webhook_request",
    "SendTestWebhooksResponse": "send_test_webhooks_response",
    "ListWebhooksResponse": "list_webhooks_response",
    "ListWebhooksResponseEndpointsValue": "list_webhooks_response",
    "RejectChangeSheetRequest": "reject_change_sheet_request",
    "AdAccountSafety": "ad_account_safety",
    "AdAccountSafetyStatus": "ad_account_safety",
    "UpdateAdAccountSafetyRequest": "update_ad_account_safety_request",
    "AdConnectSession": "ad_connect_session",
    "AdConnectSessionStatus": "ad_connect_session",
    "CreateAdConnectSessionRequest": "create_ad_connect_session_request",
    "ApprovePostResponse": "approve_post_response",
    "ApprovePostResponseStatus": "approve_post_response",
    "ForbiddenErrorBody": "forbidden_error_body",
    "ForbiddenErrorBody_Forbidden": "forbidden_error_body",
    "ForbiddenErrorBody_HumanSessionRequired": "forbidden_error_body",
    "UnprocessableEntityErrorBody": "unprocessable_entity_error_body",
    "UnprocessableEntityErrorBody_PostNotFound": "unprocessable_entity_error_body",
    "UnprocessableEntityErrorBody_PostNotEditable": "unprocessable_entity_error_body",
    "UnprocessableEntityErrorBody_EmptyPostParts": "unprocessable_entity_error_body",
    "UnprocessableEntityErrorBody_EmptyPostTargets": "unprocessable_entity_error_body",
    "UnprocessableEntityErrorBody_ConsistencyTimeout": "unprocessable_entity_error_body",
    "UnprocessableEntityErrorBody_CommandIdReused": "unprocessable_entity_error_body",
    "ConsistencyMode": "consistency_mode",
    "AcceptInvitationInput": "accept_invitation_input",
    "StreamCommit": "stream_commit",
    "ChangeMemberRoleInput": "change_member_role_input",
    "WorkspaceRole": "workspace_role",
    "CreateWorkspaceInput": "create_workspace_input",
    "EraseWorkspaceInput": "erase_workspace_input",
    "InviteMemberInput": "invite_member_input",
    "IssueApiKeyInput": "issue_api_key_input",
    "ApiScope": "api_scope",
    "RemoveMemberInput": "remove_member_input",
    "RenameWorkspaceInput": "rename_workspace_input",
    "RevokeApiKeyInput": "revoke_api_key_input",
    "RevokeInvitationInput": "revoke_invitation_input",
    "AdChangeKind": "ad_change_kind",
    "AdNetwork": "ad_network",
    "AdChangeSheet": "ad_change_sheet",
    "AdChangeSheetProposedByKind": "ad_change_sheet",
    "AdChangeStatus": "ad_change_status",
    "ApproveAdChangeInput": "approve_ad_change_input",
    "ConfigureAdAccountWritesInput": "configure_ad_account_writes_input",
    "ConnectAdAccountInput": "connect_ad_account_input",
    "AttributionWindow": "attribution_window",
    "DisconnectAdAccountInput": "disconnect_ad_account_input",
    "ProposeAdChangeInput": "propose_ad_change_input",
    "RejectAdChangeInput": "reject_ad_change_input",
    "RollbackAdChangeInput": "rollback_ad_change_input",
    "AdSpendCeiling": "ad_spend_ceiling",
    "AdAccountStatus": "ad_account_status",
    "OrganicAccountMetricSnapshot": "organic_account_metric_snapshot",
    "OrganicAccountMetricSnapshotScope": "organic_account_metric_snapshot",
    "PaginationMeta": "pagination_meta",
    "SocialPlatform": "social_platform",
    "PaidAdDailyMetric": "paid_ad_daily_metric",
    "PaidAdDailyMetricScope": "paid_ad_daily_metric",
    "AnalyticsDeltaPage": "analytics_delta_page",
    "AnalyticsDeltaPageStrictSeparationInvariant": "analytics_delta_page",
    "OrganicPostMetricSnapshot": "organic_post_metric_snapshot",
    "OrganicPostMetricSnapshotScope": "organic_post_metric_snapshot",
    "AnalyticsGranularity": "analytics_granularity",
    "AdPerformanceRow": "ad_performance_row",
    "CancelPostInput": "cancel_post_input",
    "CreatePostInput": "create_post_input",
    "CreatePostInputPartsItem": "create_post_input",
    "CreatePostInputTargetsItem": "create_post_input",
    "CreatePostInputTargetsItemOverridePartsItem": "create_post_input",
    "TargetOptions": "target_options",
    "LinkedInOptions": "linked_in_options",
    "XOptions": "x_options",
    "InstagramOptions": "instagram_options",
    "FacebookOptions": "facebook_options",
    "TikTokOptions": "tik_tok_options",
    "YouTubeOptions": "you_tube_options",
    "ThreadsOptions": "threads_options",
    "BlueskyOptions": "bluesky_options",
    "LinkedInMention": "linked_in_mention",
    "LinkedInVisibility": "linked_in_visibility",
    "XReplySettings": "x_reply_settings",
    "InstagramFormat": "instagram_format",
    "InstagramTrialReel": "instagram_trial_reel",
    "FacebookFormat": "facebook_format",
    "TikTokDeliveryMode": "tik_tok_delivery_mode",
    "TikTokPrivacyLevel": "tik_tok_privacy_level",
    "YouTubeLicense": "you_tube_license",
    "YouTubePrivacy": "you_tube_privacy",
    "ThreadsReplyControl": "threads_reply_control",
    "BlueskyContentLabel": "bluesky_content_label",
    "BlueskyReplies": "bluesky_replies",
    "RetryPostTargetResponse": "retry_post_target_response",
    "RetryPostTargetResponseStatus": "retry_post_target_response",
    "MediaType": "media_type",
    "ValidatePostResponse": "validate_post_response",
    "ValidatePostResponseIssuesItem": "validate_post_response",
    "ValidatePostResponseWarningsItem": "validate_post_response",
    "ReviewPostInput": "review_post_input",
    "ReviewPostInputDecision": "review_post_input",
    "SchedulePostInput": "schedule_post_input",
    "SubmitPostForReviewInput": "submit_post_for_review_input",
    "UpdatePostInput": "update_post_input",
    "UpdatePostInputPartsItem": "update_post_input",
    "UpdatePostInputTargetsItem": "update_post_input",
    "UpdatePostInputTargetsItemOverridePartsItem": "update_post_input",
    "CancelSubscriptionInput": "cancel_subscription_input",
    "ConfigureXGuardrailInput": "configure_x_guardrail_input",
    "XBillingMode": "x_billing_mode",
    "RemovePaymentMethodInput": "remove_payment_method_input",
    "UsageSummary": "usage_summary",
    "PlanTier": "plan_tier",
    "CapabilitiesResponse": "capabilities_response",
    "CapabilitiesResponseAds": "capabilities_response",
    "CapabilitiesResponseMode": "capabilities_response",
    "CapabilitiesResponseSocial": "capabilities_response",
    "AdNetworkCapability": "ad_network_capability",
    "AdNetworkCapabilityPausedByDefault": "ad_network_capability",
    "PlatformCapabilityState": "platform_capability_state",
    "SocialPlatformCapability": "social_platform_capability",
    "CredentialsMode": "credentials_mode",
    "ConfigureQueueSlotsInput": "configure_queue_slots_input",
    "ConfigureQueueSlotsInputSlotsItem": "configure_queue_slots_input",
    "ConfigureQueueSlotsInputSlotsItemTime": "configure_queue_slots_input",
    "ConnectSession": "connect_session",
    "ConnectSessionCandidatesItem": "connect_session",
    "ConnectSessionStatus": "connect_session",
    "BlueskyConnection": "bluesky_connection",
    "BlueskyConnectionCredentialsMode": "bluesky_connection",
    "BlueskyConnectionPlatform": "bluesky_connection",
    "BlueskyConnectionStatus": "bluesky_connection",
    "ConnectSocialAccountInput": "connect_social_account_input",
    "SocialLoginKind": "social_login_kind",
    "CreateConnectLinkInput": "create_connect_link_input",
    "DisconnectSocialAccountInput": "disconnect_social_account_input",
    "RevokeConnectLinkInput": "revoke_connect_link_input",
    "SetXAnalyticsOptInInput": "set_x_analytics_opt_in_input",
    "CreateReviewBatchInput": "create_review_batch_input",
    "RecordReviewDecisionInput": "record_review_decision_input",
    "RecordReviewDecisionInputDecision": "record_review_decision_input",
    "RevokeReviewBatchInput": "revoke_review_batch_input",
    "DeleteMediaAssetInput": "delete_media_asset_input",
    "MarkMediaReadyInput": "mark_media_ready_input",
    "MediaUploadStatus": "media_upload_status",
    "MediaUploadStatusStatus": "media_upload_status",
    "InitiateMediaUploadResponse": "initiate_media_upload_response",
    "InitiateMediaUploadResponsePartsItem": "initiate_media_upload_response",
    "InitiateMediaUploadResponseUploadMode": "initiate_media_upload_response",
    "InitiateMediaUploadResponseZeroRecompression": "initiate_media_upload_response",
    "ReserveMediaUploadInput": "reserve_media_upload_input",
    "Profile": "profile",
    "RegisterWebhookEndpointInput": "register_webhook_endpoint_input",
    "RegisterWebhookEndpointInputEventsItem": "register_webhook_endpoint_input",
    "RevokeWebhookEndpointInput": "revoke_webhook_endpoint_input",
    "ReplayWebhookDeliveryResponse": "replay_webhook_delivery_response",
    "ReplayWebhookDeliveryResponseStatus": "replay_webhook_delivery_response",
    "TestWebhookDeliveryResponse": "test_webhook_delivery_response",
    "TestWebhookDeliveryResponseStatus": "test_webhook_delivery_response",
    "ForbiddenEncoded": "forbidden_encoded",
    "ForbiddenEncodedTag": "forbidden_encoded",
    "HumanSessionRequiredEncoded": "human_session_required_encoded",
    "HumanSessionRequiredEncodedTag": "human_session_required_encoded",
    "PostNotFoundEncoded": "post_not_found_encoded",
    "PostNotFoundEncodedTag": "post_not_found_encoded",
    "PostNotEditableEncoded": "post_not_editable_encoded",
    "PostNotEditableEncodedTag": "post_not_editable_encoded",
    "EmptyPostPartsEncoded": "empty_post_parts_encoded",
    "EmptyPostPartsEncodedTag": "empty_post_parts_encoded",
    "EmptyPostTargetsEncoded": "empty_post_targets_encoded",
    "EmptyPostTargetsEncodedTag": "empty_post_targets_encoded",
    "ConsistencyTimeoutEncoded": "consistency_timeout_encoded",
    "ConsistencyTimeoutEncodedTag": "consistency_timeout_encoded",
    "CommandIdReusedEncoded": "command_id_reused_encoded",
    "CommandIdReusedEncodedTag": "command_id_reused_encoded",
    "NotSignedInEncoded": "not_signed_in_encoded",
    "NotSignedInEncodedTag": "not_signed_in_encoded",
    "AcceptInvitationForbiddenResponse": "accept_invitation_forbidden_response",
    "AcceptInvitationForbiddenResponse_Forbidden": "accept_invitation_forbidden_response",
    "AcceptInvitationForbiddenResponse_HumanSessionRequired": "accept_invitation_forbidden_response",
    "AcceptInvitationUnprocessableEntityResponse": "accept_invitation_unprocessable_entity_response",
    "AcceptInvitationUnprocessableEntityResponse_WorkspaceNotActive": "accept_invitation_unprocessable_entity_response",
    "AcceptInvitationUnprocessableEntityResponse_InvitationNotFound": "accept_invitation_unprocessable_entity_response",
    "AcceptInvitationUnprocessableEntityResponse_MemberAlreadyExists": "accept_invitation_unprocessable_entity_response",
    "AcceptInvitationUnprocessableEntityResponse_ConsistencyTimeout": "accept_invitation_unprocessable_entity_response",
    "AcceptInvitationUnprocessableEntityResponse_CommandIdReused": "accept_invitation_unprocessable_entity_response",
    "ChangeMemberRoleForbiddenResponse": "change_member_role_forbidden_response",
    "ChangeMemberRoleForbiddenResponse_Forbidden": "change_member_role_forbidden_response",
    "ChangeMemberRoleForbiddenResponse_HumanSessionRequired": "change_member_role_forbidden_response",
    "ChangeMemberRoleUnprocessableEntityResponse": "change_member_role_unprocessable_entity_response",
    "ChangeMemberRoleUnprocessableEntityResponse_WorkspaceNotActive": "change_member_role_unprocessable_entity_response",
    "ChangeMemberRoleUnprocessableEntityResponse_MemberNotFound": "change_member_role_unprocessable_entity_response",
    "ChangeMemberRoleUnprocessableEntityResponse_LastOwnerRequired": "change_member_role_unprocessable_entity_response",
    "ChangeMemberRoleUnprocessableEntityResponse_ConsistencyTimeout": "change_member_role_unprocessable_entity_response",
    "ChangeMemberRoleUnprocessableEntityResponse_CommandIdReused": "change_member_role_unprocessable_entity_response",
    "CreateForbiddenResponse": "create_forbidden_response",
    "CreateForbiddenResponse_Forbidden": "create_forbidden_response",
    "CreateForbiddenResponse_HumanSessionRequired": "create_forbidden_response",
    "WorkspacesCreateUnprocessableEntityResponse": "workspaces_create_unprocessable_entity_response",
    "WorkspacesCreateUnprocessableEntityResponse_WorkspaceAlreadyExists": "workspaces_create_unprocessable_entity_response",
    "WorkspacesCreateUnprocessableEntityResponse_ConsistencyTimeout": "workspaces_create_unprocessable_entity_response",
    "WorkspacesCreateUnprocessableEntityResponse_CommandIdReused": "workspaces_create_unprocessable_entity_response",
    "EraseForbiddenResponse": "erase_forbidden_response",
    "EraseForbiddenResponse_Forbidden": "erase_forbidden_response",
    "EraseForbiddenResponse_HumanSessionRequired": "erase_forbidden_response",
    "EraseUnprocessableEntityResponse": "erase_unprocessable_entity_response",
    "EraseUnprocessableEntityResponse_WorkspaceNotActive": "erase_unprocessable_entity_response",
    "EraseUnprocessableEntityResponse_ConsistencyTimeout": "erase_unprocessable_entity_response",
    "EraseUnprocessableEntityResponse_CommandIdReused": "erase_unprocessable_entity_response",
    "InviteMemberForbiddenResponse": "invite_member_forbidden_response",
    "InviteMemberForbiddenResponse_Forbidden": "invite_member_forbidden_response",
    "InviteMemberForbiddenResponse_HumanSessionRequired": "invite_member_forbidden_response",
    "InviteMemberUnprocessableEntityResponse": "invite_member_unprocessable_entity_response",
    "InviteMemberUnprocessableEntityResponse_WorkspaceNotActive": "invite_member_unprocessable_entity_response",
    "InviteMemberUnprocessableEntityResponse_ConsistencyTimeout": "invite_member_unprocessable_entity_response",
    "InviteMemberUnprocessableEntityResponse_CommandIdReused": "invite_member_unprocessable_entity_response",
    "IssueApiKeyForbiddenResponse": "issue_api_key_forbidden_response",
    "IssueApiKeyForbiddenResponse_Forbidden": "issue_api_key_forbidden_response",
    "IssueApiKeyForbiddenResponse_HumanSessionRequired": "issue_api_key_forbidden_response",
    "IssueApiKeyUnprocessableEntityResponse": "issue_api_key_unprocessable_entity_response",
    "IssueApiKeyUnprocessableEntityResponse_ApiKeyAlreadyExists": "issue_api_key_unprocessable_entity_response",
    "IssueApiKeyUnprocessableEntityResponse_EmptyKeyScopes": "issue_api_key_unprocessable_entity_response",
    "IssueApiKeyUnprocessableEntityResponse_ConsistencyTimeout": "issue_api_key_unprocessable_entity_response",
    "IssueApiKeyUnprocessableEntityResponse_CommandIdReused": "issue_api_key_unprocessable_entity_response",
    "RemoveMemberForbiddenResponse": "remove_member_forbidden_response",
    "RemoveMemberForbiddenResponse_Forbidden": "remove_member_forbidden_response",
    "RemoveMemberForbiddenResponse_HumanSessionRequired": "remove_member_forbidden_response",
    "RemoveMemberUnprocessableEntityResponse": "remove_member_unprocessable_entity_response",
    "RemoveMemberUnprocessableEntityResponse_WorkspaceNotActive": "remove_member_unprocessable_entity_response",
    "RemoveMemberUnprocessableEntityResponse_MemberNotFound": "remove_member_unprocessable_entity_response",
    "RemoveMemberUnprocessableEntityResponse_LastOwnerRequired": "remove_member_unprocessable_entity_response",
    "RemoveMemberUnprocessableEntityResponse_ConsistencyTimeout": "remove_member_unprocessable_entity_response",
    "RemoveMemberUnprocessableEntityResponse_CommandIdReused": "remove_member_unprocessable_entity_response",
    "RenameUnprocessableEntityResponse": "rename_unprocessable_entity_response",
    "RenameUnprocessableEntityResponse_WorkspaceNotActive": "rename_unprocessable_entity_response",
    "RenameUnprocessableEntityResponse_ConsistencyTimeout": "rename_unprocessable_entity_response",
    "RenameUnprocessableEntityResponse_CommandIdReused": "rename_unprocessable_entity_response",
    "RevokeApiKeyForbiddenResponse": "revoke_api_key_forbidden_response",
    "RevokeApiKeyForbiddenResponse_Forbidden": "revoke_api_key_forbidden_response",
    "RevokeApiKeyForbiddenResponse_HumanSessionRequired": "revoke_api_key_forbidden_response",
    "RevokeApiKeyUnprocessableEntityResponse": "revoke_api_key_unprocessable_entity_response",
    "RevokeApiKeyUnprocessableEntityResponse_ApiKeyNotFound": "revoke_api_key_unprocessable_entity_response",
    "RevokeApiKeyUnprocessableEntityResponse_ConsistencyTimeout": "revoke_api_key_unprocessable_entity_response",
    "RevokeApiKeyUnprocessableEntityResponse_CommandIdReused": "revoke_api_key_unprocessable_entity_response",
    "RevokeInvitationForbiddenResponse": "revoke_invitation_forbidden_response",
    "RevokeInvitationForbiddenResponse_Forbidden": "revoke_invitation_forbidden_response",
    "RevokeInvitationForbiddenResponse_HumanSessionRequired": "revoke_invitation_forbidden_response",
    "RevokeInvitationUnprocessableEntityResponse": "revoke_invitation_unprocessable_entity_response",
    "RevokeInvitationUnprocessableEntityResponse_WorkspaceNotActive": "revoke_invitation_unprocessable_entity_response",
    "RevokeInvitationUnprocessableEntityResponse_InvitationNotFound": "revoke_invitation_unprocessable_entity_response",
    "RevokeInvitationUnprocessableEntityResponse_ConsistencyTimeout": "revoke_invitation_unprocessable_entity_response",
    "RevokeInvitationUnprocessableEntityResponse_CommandIdReused": "revoke_invitation_unprocessable_entity_response",
    "ApiBadRequestErrorEncoded": "api_bad_request_error_encoded",
    "ApiBadRequestErrorEncodedTag": "api_bad_request_error_encoded",
    "ApiBadRequestErrorEncodedError": "api_bad_request_error_encoded",
    "ApiUnauthorizedErrorEncoded": "api_unauthorized_error_encoded",
    "ApiUnauthorizedErrorEncodedTag": "api_unauthorized_error_encoded",
    "ApiUnauthorizedErrorEncodedError": "api_unauthorized_error_encoded",
    "ApiForbiddenErrorEncoded": "api_forbidden_error_encoded",
    "ApiForbiddenErrorEncodedTag": "api_forbidden_error_encoded",
    "ApiForbiddenErrorEncodedError": "api_forbidden_error_encoded",
    "ApiNotFoundErrorEncoded": "api_not_found_error_encoded",
    "ApiNotFoundErrorEncodedTag": "api_not_found_error_encoded",
    "ApiNotFoundErrorEncodedError": "api_not_found_error_encoded",
    "ApiConflictErrorEncoded": "api_conflict_error_encoded",
    "ApiConflictErrorEncodedTag": "api_conflict_error_encoded",
    "ApiConflictErrorEncodedError": "api_conflict_error_encoded",
    "ApiServiceUnavailableErrorEncoded": "api_service_unavailable_error_encoded",
    "ApiServiceUnavailableErrorEncodedTag": "api_service_unavailable_error_encoded",
    "ApiServiceUnavailableErrorEncodedError": "api_service_unavailable_error_encoded",
    "ApproveChangeForbiddenResponse": "approve_change_forbidden_response",
    "ApproveChangeForbiddenResponse_Forbidden": "approve_change_forbidden_response",
    "ApproveChangeForbiddenResponse_HumanSessionRequired": "approve_change_forbidden_response",
    "ApproveChangeUnprocessableEntityResponse": "approve_change_unprocessable_entity_response",
    "ApproveChangeUnprocessableEntityResponse_AdAccountNotFound": "approve_change_unprocessable_entity_response",
    "ApproveChangeUnprocessableEntityResponse_ProposalNotFound": "approve_change_unprocessable_entity_response",
    "ApproveChangeUnprocessableEntityResponse_ProposalNotPending": "approve_change_unprocessable_entity_response",
    "ApproveChangeUnprocessableEntityResponse_AdAccountNotApprovedForWrites": "approve_change_unprocessable_entity_response",
    "ApproveChangeUnprocessableEntityResponse_AdAccountCurrencyUnknown": "approve_change_unprocessable_entity_response",
    "ApproveChangeUnprocessableEntityResponse_AdSpendCeilingExceeded": "approve_change_unprocessable_entity_response",
    "ApproveChangeUnprocessableEntityResponse_ConsistencyTimeout": "approve_change_unprocessable_entity_response",
    "ApproveChangeUnprocessableEntityResponse_CommandIdReused": "approve_change_unprocessable_entity_response",
    "ConfigureWritesForbiddenResponse": "configure_writes_forbidden_response",
    "ConfigureWritesForbiddenResponse_Forbidden": "configure_writes_forbidden_response",
    "ConfigureWritesForbiddenResponse_HumanSessionRequired": "configure_writes_forbidden_response",
    "ConfigureWritesUnprocessableEntityResponse": "configure_writes_unprocessable_entity_response",
    "ConfigureWritesUnprocessableEntityResponse_AdAccountNotFound": "configure_writes_unprocessable_entity_response",
    "ConfigureWritesUnprocessableEntityResponse_AdAccountDisconnectedError": "configure_writes_unprocessable_entity_response",
    "ConfigureWritesUnprocessableEntityResponse_AdAccountCurrencyUnknown": "configure_writes_unprocessable_entity_response",
    "ConfigureWritesUnprocessableEntityResponse_InvalidSpendCeiling": "configure_writes_unprocessable_entity_response",
    "ConfigureWritesUnprocessableEntityResponse_ConsistencyTimeout": "configure_writes_unprocessable_entity_response",
    "ConfigureWritesUnprocessableEntityResponse_CommandIdReused": "configure_writes_unprocessable_entity_response",
    "ConnectAccountUnprocessableEntityResponse": "connect_account_unprocessable_entity_response",
    "ConnectAccountUnprocessableEntityResponse_ConsistencyTimeout": "connect_account_unprocessable_entity_response",
    "ConnectAccountUnprocessableEntityResponse_CommandIdReused": "connect_account_unprocessable_entity_response",
    "DisconnectAccountForbiddenResponse": "disconnect_account_forbidden_response",
    "DisconnectAccountForbiddenResponse_Forbidden": "disconnect_account_forbidden_response",
    "DisconnectAccountForbiddenResponse_HumanSessionRequired": "disconnect_account_forbidden_response",
    "DisconnectAccountUnprocessableEntityResponse": "disconnect_account_unprocessable_entity_response",
    "DisconnectAccountUnprocessableEntityResponse_AdAccountNotFound": "disconnect_account_unprocessable_entity_response",
    "DisconnectAccountUnprocessableEntityResponse_ConsistencyTimeout": "disconnect_account_unprocessable_entity_response",
    "DisconnectAccountUnprocessableEntityResponse_CommandIdReused": "disconnect_account_unprocessable_entity_response",
    "ProposeChangeUnprocessableEntityResponse": "propose_change_unprocessable_entity_response",
    "ProposeChangeUnprocessableEntityResponse_ProposalAlreadyExists": "propose_change_unprocessable_entity_response",
    "ProposeChangeUnprocessableEntityResponse_ConsistencyTimeout": "propose_change_unprocessable_entity_response",
    "ProposeChangeUnprocessableEntityResponse_CommandIdReused": "propose_change_unprocessable_entity_response",
    "RejectChangeForbiddenResponse": "reject_change_forbidden_response",
    "RejectChangeForbiddenResponse_Forbidden": "reject_change_forbidden_response",
    "RejectChangeForbiddenResponse_HumanSessionRequired": "reject_change_forbidden_response",
    "RejectChangeUnprocessableEntityResponse": "reject_change_unprocessable_entity_response",
    "RejectChangeUnprocessableEntityResponse_ProposalNotFound": "reject_change_unprocessable_entity_response",
    "RejectChangeUnprocessableEntityResponse_ProposalNotPending": "reject_change_unprocessable_entity_response",
    "RejectChangeUnprocessableEntityResponse_ConsistencyTimeout": "reject_change_unprocessable_entity_response",
    "RejectChangeUnprocessableEntityResponse_CommandIdReused": "reject_change_unprocessable_entity_response",
    "RollbackChangeForbiddenResponse": "rollback_change_forbidden_response",
    "RollbackChangeForbiddenResponse_Forbidden": "rollback_change_forbidden_response",
    "RollbackChangeForbiddenResponse_HumanSessionRequired": "rollback_change_forbidden_response",
    "RollbackChangeUnprocessableEntityResponse": "rollback_change_unprocessable_entity_response",
    "RollbackChangeUnprocessableEntityResponse_ProposalNotFound": "rollback_change_unprocessable_entity_response",
    "RollbackChangeUnprocessableEntityResponse_ProposalNotVerified": "rollback_change_unprocessable_entity_response",
    "RollbackChangeUnprocessableEntityResponse_ConsistencyTimeout": "rollback_change_unprocessable_entity_response",
    "RollbackChangeUnprocessableEntityResponse_CommandIdReused": "rollback_change_unprocessable_entity_response",
    "CancelUnprocessableEntityResponse": "cancel_unprocessable_entity_response",
    "CancelUnprocessableEntityResponse_PostNotFound": "cancel_unprocessable_entity_response",
    "CancelUnprocessableEntityResponse_ConsistencyTimeout": "cancel_unprocessable_entity_response",
    "CancelUnprocessableEntityResponse_CommandIdReused": "cancel_unprocessable_entity_response",
    "PostsCreateUnprocessableEntityResponse": "posts_create_unprocessable_entity_response",
    "PostsCreateUnprocessableEntityResponse_PostAlreadyExists": "posts_create_unprocessable_entity_response",
    "PostsCreateUnprocessableEntityResponse_EmptyPostParts": "posts_create_unprocessable_entity_response",
    "PostsCreateUnprocessableEntityResponse_EmptyPostTargets": "posts_create_unprocessable_entity_response",
    "PostsCreateUnprocessableEntityResponse_ConsistencyTimeout": "posts_create_unprocessable_entity_response",
    "PostsCreateUnprocessableEntityResponse_CommandIdReused": "posts_create_unprocessable_entity_response",
    "ReviewForbiddenResponse": "review_forbidden_response",
    "ReviewForbiddenResponse_Forbidden": "review_forbidden_response",
    "ReviewForbiddenResponse_HumanSessionRequired": "review_forbidden_response",
    "ReviewUnprocessableEntityResponse": "review_unprocessable_entity_response",
    "ReviewUnprocessableEntityResponse_PostNotFound": "review_unprocessable_entity_response",
    "ReviewUnprocessableEntityResponse_PostNotEditable": "review_unprocessable_entity_response",
    "ReviewUnprocessableEntityResponse_ConsistencyTimeout": "review_unprocessable_entity_response",
    "ReviewUnprocessableEntityResponse_CommandIdReused": "review_unprocessable_entity_response",
    "ScheduleForbiddenResponse": "schedule_forbidden_response",
    "ScheduleForbiddenResponse_Forbidden": "schedule_forbidden_response",
    "ScheduleForbiddenResponse_HumanSessionRequired": "schedule_forbidden_response",
    "ScheduleUnprocessableEntityResponse": "schedule_unprocessable_entity_response",
    "ScheduleUnprocessableEntityResponse_PostNotFound": "schedule_unprocessable_entity_response",
    "ScheduleUnprocessableEntityResponse_PostCannotSchedule": "schedule_unprocessable_entity_response",
    "ScheduleUnprocessableEntityResponse_ConsistencyTimeout": "schedule_unprocessable_entity_response",
    "ScheduleUnprocessableEntityResponse_CommandIdReused": "schedule_unprocessable_entity_response",
    "SubmitForReviewUnprocessableEntityResponse": "submit_for_review_unprocessable_entity_response",
    "SubmitForReviewUnprocessableEntityResponse_PostNotFound": "submit_for_review_unprocessable_entity_response",
    "SubmitForReviewUnprocessableEntityResponse_PostNotEditable": "submit_for_review_unprocessable_entity_response",
    "SubmitForReviewUnprocessableEntityResponse_ConsistencyTimeout": "submit_for_review_unprocessable_entity_response",
    "SubmitForReviewUnprocessableEntityResponse_CommandIdReused": "submit_for_review_unprocessable_entity_response",
    "UpdateUnprocessableEntityResponse": "update_unprocessable_entity_response",
    "UpdateUnprocessableEntityResponse_PostNotFound": "update_unprocessable_entity_response",
    "UpdateUnprocessableEntityResponse_PostNotEditable": "update_unprocessable_entity_response",
    "UpdateUnprocessableEntityResponse_EmptyPostParts": "update_unprocessable_entity_response",
    "UpdateUnprocessableEntityResponse_EmptyPostTargets": "update_unprocessable_entity_response",
    "UpdateUnprocessableEntityResponse_ConsistencyTimeout": "update_unprocessable_entity_response",
    "UpdateUnprocessableEntityResponse_CommandIdReused": "update_unprocessable_entity_response",
    "CancelSubscriptionForbiddenResponse": "cancel_subscription_forbidden_response",
    "CancelSubscriptionForbiddenResponse_Forbidden": "cancel_subscription_forbidden_response",
    "CancelSubscriptionForbiddenResponse_HumanSessionRequired": "cancel_subscription_forbidden_response",
    "CancelSubscriptionUnprocessableEntityResponse": "cancel_subscription_unprocessable_entity_response",
    "CancelSubscriptionUnprocessableEntityResponse_BillingNotActive": "cancel_subscription_unprocessable_entity_response",
    "CancelSubscriptionUnprocessableEntityResponse_ConsistencyTimeout": "cancel_subscription_unprocessable_entity_response",
    "CancelSubscriptionUnprocessableEntityResponse_CommandIdReused": "cancel_subscription_unprocessable_entity_response",
    "ConfigureXGuardrailForbiddenResponse": "configure_x_guardrail_forbidden_response",
    "ConfigureXGuardrailForbiddenResponse_Forbidden": "configure_x_guardrail_forbidden_response",
    "ConfigureXGuardrailForbiddenResponse_HumanSessionRequired": "configure_x_guardrail_forbidden_response",
    "ConfigureXGuardrailUnprocessableEntityResponse": "configure_x_guardrail_unprocessable_entity_response",
    "ConfigureXGuardrailUnprocessableEntityResponse_BillingNotActive": "configure_x_guardrail_unprocessable_entity_response",
    "ConfigureXGuardrailUnprocessableEntityResponse_ConsistencyTimeout": "configure_x_guardrail_unprocessable_entity_response",
    "ConfigureXGuardrailUnprocessableEntityResponse_CommandIdReused": "configure_x_guardrail_unprocessable_entity_response",
    "RemovePaymentMethodForbiddenResponse": "remove_payment_method_forbidden_response",
    "RemovePaymentMethodForbiddenResponse_Forbidden": "remove_payment_method_forbidden_response",
    "RemovePaymentMethodForbiddenResponse_HumanSessionRequired": "remove_payment_method_forbidden_response",
    "RemovePaymentMethodUnprocessableEntityResponse": "remove_payment_method_unprocessable_entity_response",
    "RemovePaymentMethodUnprocessableEntityResponse_BillingNotActive": "remove_payment_method_unprocessable_entity_response",
    "RemovePaymentMethodUnprocessableEntityResponse_ActiveSubscriptionBlocksCardRemoval": "remove_payment_method_unprocessable_entity_response",
    "RemovePaymentMethodUnprocessableEntityResponse_ConsistencyTimeout": "remove_payment_method_unprocessable_entity_response",
    "RemovePaymentMethodUnprocessableEntityResponse_CommandIdReused": "remove_payment_method_unprocessable_entity_response",
    "ConfigureSlotsUnprocessableEntityResponse": "configure_slots_unprocessable_entity_response",
    "ConfigureSlotsUnprocessableEntityResponse_ConsistencyTimeout": "configure_slots_unprocessable_entity_response",
    "ConfigureSlotsUnprocessableEntityResponse_CommandIdReused": "configure_slots_unprocessable_entity_response",
    "ConnectForbiddenResponse": "connect_forbidden_response",
    "ConnectForbiddenResponse_Forbidden": "connect_forbidden_response",
    "ConnectForbiddenResponse_HumanSessionRequired": "connect_forbidden_response",
    "ConnectUnprocessableEntityResponse": "connect_unprocessable_entity_response",
    "ConnectUnprocessableEntityResponse_ConsistencyTimeout": "connect_unprocessable_entity_response",
    "ConnectUnprocessableEntityResponse_CommandIdReused": "connect_unprocessable_entity_response",
    "CreateConnectLinkForbiddenResponse": "create_connect_link_forbidden_response",
    "CreateConnectLinkForbiddenResponse_Forbidden": "create_connect_link_forbidden_response",
    "CreateConnectLinkForbiddenResponse_HumanSessionRequired": "create_connect_link_forbidden_response",
    "CreateConnectLinkUnprocessableEntityResponse": "create_connect_link_unprocessable_entity_response",
    "CreateConnectLinkUnprocessableEntityResponse_ConnectLinkAlreadyExists": "create_connect_link_unprocessable_entity_response",
    "CreateConnectLinkUnprocessableEntityResponse_ConsistencyTimeout": "create_connect_link_unprocessable_entity_response",
    "CreateConnectLinkUnprocessableEntityResponse_CommandIdReused": "create_connect_link_unprocessable_entity_response",
    "DisconnectForbiddenResponse": "disconnect_forbidden_response",
    "DisconnectForbiddenResponse_Forbidden": "disconnect_forbidden_response",
    "DisconnectForbiddenResponse_HumanSessionRequired": "disconnect_forbidden_response",
    "DisconnectUnprocessableEntityResponse": "disconnect_unprocessable_entity_response",
    "DisconnectUnprocessableEntityResponse_ConnectionNotFound": "disconnect_unprocessable_entity_response",
    "DisconnectUnprocessableEntityResponse_ConsistencyTimeout": "disconnect_unprocessable_entity_response",
    "DisconnectUnprocessableEntityResponse_CommandIdReused": "disconnect_unprocessable_entity_response",
    "RevokeConnectLinkForbiddenResponse": "revoke_connect_link_forbidden_response",
    "RevokeConnectLinkForbiddenResponse_Forbidden": "revoke_connect_link_forbidden_response",
    "RevokeConnectLinkForbiddenResponse_HumanSessionRequired": "revoke_connect_link_forbidden_response",
    "RevokeConnectLinkUnprocessableEntityResponse": "revoke_connect_link_unprocessable_entity_response",
    "RevokeConnectLinkUnprocessableEntityResponse_ConnectLinkNotFound": "revoke_connect_link_unprocessable_entity_response",
    "RevokeConnectLinkUnprocessableEntityResponse_ConsistencyTimeout": "revoke_connect_link_unprocessable_entity_response",
    "RevokeConnectLinkUnprocessableEntityResponse_CommandIdReused": "revoke_connect_link_unprocessable_entity_response",
    "SetXAnalyticsOptInForbiddenResponse": "set_x_analytics_opt_in_forbidden_response",
    "SetXAnalyticsOptInForbiddenResponse_Forbidden": "set_x_analytics_opt_in_forbidden_response",
    "SetXAnalyticsOptInForbiddenResponse_HumanSessionRequired": "set_x_analytics_opt_in_forbidden_response",
    "SetXAnalyticsOptInUnprocessableEntityResponse": "set_x_analytics_opt_in_unprocessable_entity_response",
    "SetXAnalyticsOptInUnprocessableEntityResponse_ConnectionNotFound": "set_x_analytics_opt_in_unprocessable_entity_response",
    "SetXAnalyticsOptInUnprocessableEntityResponse_ConnectionDisconnected": "set_x_analytics_opt_in_unprocessable_entity_response",
    "SetXAnalyticsOptInUnprocessableEntityResponse_XPlatformOnly": "set_x_analytics_opt_in_unprocessable_entity_response",
    "SetXAnalyticsOptInUnprocessableEntityResponse_ConsistencyTimeout": "set_x_analytics_opt_in_unprocessable_entity_response",
    "SetXAnalyticsOptInUnprocessableEntityResponse_CommandIdReused": "set_x_analytics_opt_in_unprocessable_entity_response",
    "CreateBatchUnprocessableEntityResponse": "create_batch_unprocessable_entity_response",
    "CreateBatchUnprocessableEntityResponse_ReviewBatchAlreadyExists": "create_batch_unprocessable_entity_response",
    "CreateBatchUnprocessableEntityResponse_ReviewBatchEmpty": "create_batch_unprocessable_entity_response",
    "CreateBatchUnprocessableEntityResponse_ConsistencyTimeout": "create_batch_unprocessable_entity_response",
    "CreateBatchUnprocessableEntityResponse_CommandIdReused": "create_batch_unprocessable_entity_response",
    "RecordDecisionUnprocessableEntityResponse": "record_decision_unprocessable_entity_response",
    "RecordDecisionUnprocessableEntityResponse_ReviewBatchNotFound": "record_decision_unprocessable_entity_response",
    "RecordDecisionUnprocessableEntityResponse_ReviewBatchClosed": "record_decision_unprocessable_entity_response",
    "RecordDecisionUnprocessableEntityResponse_ReviewBatchExpired": "record_decision_unprocessable_entity_response",
    "RecordDecisionUnprocessableEntityResponse_InvalidReviewToken": "record_decision_unprocessable_entity_response",
    "RecordDecisionUnprocessableEntityResponse_PostNotInReviewBatch": "record_decision_unprocessable_entity_response",
    "RecordDecisionUnprocessableEntityResponse_ConsistencyTimeout": "record_decision_unprocessable_entity_response",
    "RecordDecisionUnprocessableEntityResponse_CommandIdReused": "record_decision_unprocessable_entity_response",
    "RevokeBatchUnprocessableEntityResponse": "revoke_batch_unprocessable_entity_response",
    "RevokeBatchUnprocessableEntityResponse_ReviewBatchNotFound": "revoke_batch_unprocessable_entity_response",
    "RevokeBatchUnprocessableEntityResponse_ConsistencyTimeout": "revoke_batch_unprocessable_entity_response",
    "RevokeBatchUnprocessableEntityResponse_CommandIdReused": "revoke_batch_unprocessable_entity_response",
    "DeleteUnprocessableEntityResponse": "delete_unprocessable_entity_response",
    "DeleteUnprocessableEntityResponse_MediaNotFound": "delete_unprocessable_entity_response",
    "DeleteUnprocessableEntityResponse_ConsistencyTimeout": "delete_unprocessable_entity_response",
    "DeleteUnprocessableEntityResponse_CommandIdReused": "delete_unprocessable_entity_response",
    "MarkReadyUnprocessableEntityResponse": "mark_ready_unprocessable_entity_response",
    "MarkReadyUnprocessableEntityResponse_MediaNotFound": "mark_ready_unprocessable_entity_response",
    "MarkReadyUnprocessableEntityResponse_MediaAlreadyDeleted": "mark_ready_unprocessable_entity_response",
    "MarkReadyUnprocessableEntityResponse_ConsistencyTimeout": "mark_ready_unprocessable_entity_response",
    "MarkReadyUnprocessableEntityResponse_CommandIdReused": "mark_ready_unprocessable_entity_response",
    "ReserveUploadUnprocessableEntityResponse": "reserve_upload_unprocessable_entity_response",
    "ReserveUploadUnprocessableEntityResponse_MediaAlreadyExists": "reserve_upload_unprocessable_entity_response",
    "ReserveUploadUnprocessableEntityResponse_ConsistencyTimeout": "reserve_upload_unprocessable_entity_response",
    "ReserveUploadUnprocessableEntityResponse_CommandIdReused": "reserve_upload_unprocessable_entity_response",
    "RegisterForbiddenResponse": "register_forbidden_response",
    "RegisterForbiddenResponse_Forbidden": "register_forbidden_response",
    "RegisterForbiddenResponse_HumanSessionRequired": "register_forbidden_response",
    "RegisterUnprocessableEntityResponse": "register_unprocessable_entity_response",
    "RegisterUnprocessableEntityResponse_WebhookAlreadyExists": "register_unprocessable_entity_response",
    "RegisterUnprocessableEntityResponse_EmptyWebhookEvents": "register_unprocessable_entity_response",
    "RegisterUnprocessableEntityResponse_ConsistencyTimeout": "register_unprocessable_entity_response",
    "RegisterUnprocessableEntityResponse_CommandIdReused": "register_unprocessable_entity_response",
    "RevokeForbiddenResponse": "revoke_forbidden_response",
    "RevokeForbiddenResponse_Forbidden": "revoke_forbidden_response",
    "RevokeForbiddenResponse_HumanSessionRequired": "revoke_forbidden_response",
    "RevokeUnprocessableEntityResponse": "revoke_unprocessable_entity_response",
    "RevokeUnprocessableEntityResponse_WebhookNotFound": "revoke_unprocessable_entity_response",
    "RevokeUnprocessableEntityResponse_ConsistencyTimeout": "revoke_unprocessable_entity_response",
    "RevokeUnprocessableEntityResponse_CommandIdReused": "revoke_unprocessable_entity_response",
    "WorkspaceNotActiveEncoded": "workspace_not_active_encoded",
    "WorkspaceNotActiveEncodedTag": "workspace_not_active_encoded",
    "InvitationNotFoundEncoded": "invitation_not_found_encoded",
    "InvitationNotFoundEncodedTag": "invitation_not_found_encoded",
    "MemberAlreadyExistsEncoded": "member_already_exists_encoded",
    "MemberAlreadyExistsEncodedTag": "member_already_exists_encoded",
    "MemberNotFoundEncoded": "member_not_found_encoded",
    "MemberNotFoundEncodedTag": "member_not_found_encoded",
    "LastOwnerRequiredEncoded": "last_owner_required_encoded",
    "LastOwnerRequiredEncodedTag": "last_owner_required_encoded",
    "WorkspaceAlreadyExistsEncoded": "workspace_already_exists_encoded",
    "WorkspaceAlreadyExistsEncodedTag": "workspace_already_exists_encoded",
    "ApiKeyAlreadyExistsEncoded": "api_key_already_exists_encoded",
    "ApiKeyAlreadyExistsEncodedTag": "api_key_already_exists_encoded",
    "EmptyKeyScopesEncoded": "empty_key_scopes_encoded",
    "EmptyKeyScopesEncodedTag": "empty_key_scopes_encoded",
    "ApiKeyNotFoundEncoded": "api_key_not_found_encoded",
    "ApiKeyNotFoundEncodedTag": "api_key_not_found_encoded",
    "ApiErrorCode": "api_error_code",
    "AdAccountNotFoundEncoded": "ad_account_not_found_encoded",
    "AdAccountNotFoundEncodedTag": "ad_account_not_found_encoded",
    "ProposalNotFoundEncoded": "proposal_not_found_encoded",
    "ProposalNotFoundEncodedTag": "proposal_not_found_encoded",
    "ProposalNotPendingEncoded": "proposal_not_pending_encoded",
    "ProposalNotPendingEncodedTag": "proposal_not_pending_encoded",
    "AdAccountNotApprovedForWritesEncoded": "ad_account_not_approved_for_writes_encoded",
    "AdAccountNotApprovedForWritesEncodedTag": "ad_account_not_approved_for_writes_encoded",
    "AdAccountCurrencyUnknownEncoded": "ad_account_currency_unknown_encoded",
    "AdAccountCurrencyUnknownEncodedTag": "ad_account_currency_unknown_encoded",
    "AdSpendCeilingExceededEncoded": "ad_spend_ceiling_exceeded_encoded",
    "AdSpendCeilingExceededEncodedTag": "ad_spend_ceiling_exceeded_encoded",
    "AdAccountDisconnectedErrorEncoded": "ad_account_disconnected_error_encoded",
    "AdAccountDisconnectedErrorEncodedTag": "ad_account_disconnected_error_encoded",
    "InvalidSpendCeilingEncoded": "invalid_spend_ceiling_encoded",
    "InvalidSpendCeilingEncodedTag": "invalid_spend_ceiling_encoded",
    "ProposalAlreadyExistsEncoded": "proposal_already_exists_encoded",
    "ProposalAlreadyExistsEncodedTag": "proposal_already_exists_encoded",
    "ProposalNotVerifiedEncoded": "proposal_not_verified_encoded",
    "ProposalNotVerifiedEncodedTag": "proposal_not_verified_encoded",
    "PostAlreadyExistsEncoded": "post_already_exists_encoded",
    "PostAlreadyExistsEncodedTag": "post_already_exists_encoded",
    "PostCannotScheduleEncoded": "post_cannot_schedule_encoded",
    "PostCannotScheduleEncodedTag": "post_cannot_schedule_encoded",
    "BillingNotActiveEncoded": "billing_not_active_encoded",
    "BillingNotActiveEncodedTag": "billing_not_active_encoded",
    "ActiveSubscriptionBlocksCardRemovalEncoded": "active_subscription_blocks_card_removal_encoded",
    "ActiveSubscriptionBlocksCardRemovalEncodedTag": "active_subscription_blocks_card_removal_encoded",
    "ConnectLinkAlreadyExistsEncoded": "connect_link_already_exists_encoded",
    "ConnectLinkAlreadyExistsEncodedTag": "connect_link_already_exists_encoded",
    "ConnectionNotFoundEncoded": "connection_not_found_encoded",
    "ConnectionNotFoundEncodedTag": "connection_not_found_encoded",
    "ConnectLinkNotFoundEncoded": "connect_link_not_found_encoded",
    "ConnectLinkNotFoundEncodedTag": "connect_link_not_found_encoded",
    "ConnectionDisconnectedEncoded": "connection_disconnected_encoded",
    "ConnectionDisconnectedEncodedTag": "connection_disconnected_encoded",
    "XPlatformOnlyEncoded": "x_platform_only_encoded",
    "XPlatformOnlyEncodedTag": "x_platform_only_encoded",
    "ReviewBatchAlreadyExistsEncoded": "review_batch_already_exists_encoded",
    "ReviewBatchAlreadyExistsEncodedTag": "review_batch_already_exists_encoded",
    "ReviewBatchEmptyEncoded": "review_batch_empty_encoded",
    "ReviewBatchEmptyEncodedTag": "review_batch_empty_encoded",
    "ReviewBatchNotFoundEncoded": "review_batch_not_found_encoded",
    "ReviewBatchNotFoundEncodedTag": "review_batch_not_found_encoded",
    "ReviewBatchClosedEncoded": "review_batch_closed_encoded",
    "ReviewBatchClosedEncodedTag": "review_batch_closed_encoded",
    "ReviewBatchExpiredEncoded": "review_batch_expired_encoded",
    "ReviewBatchExpiredEncodedTag": "review_batch_expired_encoded",
    "InvalidReviewTokenEncoded": "invalid_review_token_encoded",
    "InvalidReviewTokenEncodedTag": "invalid_review_token_encoded",
    "PostNotInReviewBatchEncoded": "post_not_in_review_batch_encoded",
    "PostNotInReviewBatchEncodedTag": "post_not_in_review_batch_encoded",
    "MediaNotFoundEncoded": "media_not_found_encoded",
    "MediaNotFoundEncodedTag": "media_not_found_encoded",
    "MediaAlreadyDeletedEncoded": "media_already_deleted_encoded",
    "MediaAlreadyDeletedEncodedTag": "media_already_deleted_encoded",
    "MediaAlreadyExistsEncoded": "media_already_exists_encoded",
    "MediaAlreadyExistsEncodedTag": "media_already_exists_encoded",
    "WebhookAlreadyExistsEncoded": "webhook_already_exists_encoded",
    "WebhookAlreadyExistsEncodedTag": "webhook_already_exists_encoded",
    "EmptyWebhookEventsEncoded": "empty_webhook_events_encoded",
    "EmptyWebhookEventsEncodedTag": "empty_webhook_events_encoded",
    "WebhookNotFoundEncoded": "webhook_not_found_encoded",
    "WebhookNotFoundEncodedTag": "webhook_not_found_encoded",
    "Iso4217Currency": "iso4217_currency",
    "NotSignedInEncodedData": "not_signed_in_encoded",
    "AcceptInvitationForbiddenResponseData": "accept_invitation_forbidden_response",
    "AcceptInvitationUnprocessableEntityResponseData": "accept_invitation_unprocessable_entity_response",
    "ChangeMemberRoleForbiddenResponseData": "change_member_role_forbidden_response",
    "ChangeMemberRoleUnprocessableEntityResponseData": "change_member_role_unprocessable_entity_response",
    "CreateForbiddenResponseData": "create_forbidden_response",
    "WorkspacesCreateUnprocessableEntityResponseData": "workspaces_create_unprocessable_entity_response",
    "EraseForbiddenResponseData": "erase_forbidden_response",
    "EraseUnprocessableEntityResponseData": "erase_unprocessable_entity_response",
    "InviteMemberForbiddenResponseData": "invite_member_forbidden_response",
    "InviteMemberUnprocessableEntityResponseData": "invite_member_unprocessable_entity_response",
    "IssueApiKeyForbiddenResponseData": "issue_api_key_forbidden_response",
    "IssueApiKeyUnprocessableEntityResponseData": "issue_api_key_unprocessable_entity_response",
    "RemoveMemberForbiddenResponseData": "remove_member_forbidden_response",
    "RemoveMemberUnprocessableEntityResponseData": "remove_member_unprocessable_entity_response",
    "ForbiddenEncodedData": "forbidden_encoded",
    "RenameUnprocessableEntityResponseData": "rename_unprocessable_entity_response",
    "RevokeApiKeyForbiddenResponseData": "revoke_api_key_forbidden_response",
    "RevokeApiKeyUnprocessableEntityResponseData": "revoke_api_key_unprocessable_entity_response",
    "RevokeInvitationForbiddenResponseData": "revoke_invitation_forbidden_response",
    "RevokeInvitationUnprocessableEntityResponseData": "revoke_invitation_unprocessable_entity_response",
    "ConsistencyTimeoutEncodedData": "consistency_timeout_encoded",
    "ApiBadRequestErrorEncodedData": "api_bad_request_error_encoded",
    "ApiUnauthorizedErrorEncodedData": "api_unauthorized_error_encoded",
    "ApiForbiddenErrorEncodedData": "api_forbidden_error_encoded",
    "ApiNotFoundErrorEncodedData": "api_not_found_error_encoded",
    "ApiConflictErrorEncodedData": "api_conflict_error_encoded",
    "ApiServiceUnavailableErrorEncodedData": "api_service_unavailable_error_encoded",
    "ApproveChangeForbiddenResponseData": "approve_change_forbidden_response",
    "ApproveChangeUnprocessableEntityResponseData": "approve_change_unprocessable_entity_response",
    "ConfigureWritesForbiddenResponseData": "configure_writes_forbidden_response",
    "ConfigureWritesUnprocessableEntityResponseData": "configure_writes_unprocessable_entity_response",
    "ConnectAccountUnprocessableEntityResponseData": "connect_account_unprocessable_entity_response",
    "DisconnectAccountForbiddenResponseData": "disconnect_account_forbidden_response",
    "DisconnectAccountUnprocessableEntityResponseData": "disconnect_account_unprocessable_entity_response",
    "ProposeChangeUnprocessableEntityResponseData": "propose_change_unprocessable_entity_response",
    "RejectChangeForbiddenResponseData": "reject_change_forbidden_response",
    "RejectChangeUnprocessableEntityResponseData": "reject_change_unprocessable_entity_response",
    "RollbackChangeForbiddenResponseData": "rollback_change_forbidden_response",
    "RollbackChangeUnprocessableEntityResponseData": "rollback_change_unprocessable_entity_response",
    "CancelUnprocessableEntityResponseData": "cancel_unprocessable_entity_response",
    "PostsCreateUnprocessableEntityResponseData": "posts_create_unprocessable_entity_response",
    "ReviewForbiddenResponseData": "review_forbidden_response",
    "ReviewUnprocessableEntityResponseData": "review_unprocessable_entity_response",
    "ScheduleForbiddenResponseData": "schedule_forbidden_response",
    "ScheduleUnprocessableEntityResponseData": "schedule_unprocessable_entity_response",
    "SubmitForReviewUnprocessableEntityResponseData": "submit_for_review_unprocessable_entity_response",
    "UpdateUnprocessableEntityResponseData": "update_unprocessable_entity_response",
    "CancelSubscriptionForbiddenResponseData": "cancel_subscription_forbidden_response",
    "CancelSubscriptionUnprocessableEntityResponseData": "cancel_subscription_unprocessable_entity_response",
    "ConfigureXGuardrailForbiddenResponseData": "configure_x_guardrail_forbidden_response",
    "ConfigureXGuardrailUnprocessableEntityResponseData": "configure_x_guardrail_unprocessable_entity_response",
    "RemovePaymentMethodForbiddenResponseData": "remove_payment_method_forbidden_response",
    "RemovePaymentMethodUnprocessableEntityResponseData": "remove_payment_method_unprocessable_entity_response",
    "ConfigureSlotsUnprocessableEntityResponseData": "configure_slots_unprocessable_entity_response",
    "ConnectForbiddenResponseData": "connect_forbidden_response",
    "ConnectUnprocessableEntityResponseData": "connect_unprocessable_entity_response",
    "CreateConnectLinkForbiddenResponseData": "create_connect_link_forbidden_response",
    "CreateConnectLinkUnprocessableEntityResponseData": "create_connect_link_unprocessable_entity_response",
    "DisconnectForbiddenResponseData": "disconnect_forbidden_response",
    "DisconnectUnprocessableEntityResponseData": "disconnect_unprocessable_entity_response",
    "RevokeConnectLinkForbiddenResponseData": "revoke_connect_link_forbidden_response",
    "RevokeConnectLinkUnprocessableEntityResponseData": "revoke_connect_link_unprocessable_entity_response",
    "SetXAnalyticsOptInForbiddenResponseData": "set_x_analytics_opt_in_forbidden_response",
    "SetXAnalyticsOptInUnprocessableEntityResponseData": "set_x_analytics_opt_in_unprocessable_entity_response",
    "CreateBatchUnprocessableEntityResponseData": "create_batch_unprocessable_entity_response",
    "RecordDecisionUnprocessableEntityResponseData": "record_decision_unprocessable_entity_response",
    "RevokeBatchUnprocessableEntityResponseData": "revoke_batch_unprocessable_entity_response",
    "DeleteUnprocessableEntityResponseData": "delete_unprocessable_entity_response",
    "MarkReadyUnprocessableEntityResponseData": "mark_ready_unprocessable_entity_response",
    "ReserveUploadUnprocessableEntityResponseData": "reserve_upload_unprocessable_entity_response",
    "RegisterForbiddenResponseData": "register_forbidden_response",
    "RegisterUnprocessableEntityResponseData": "register_unprocessable_entity_response",
    "RevokeForbiddenResponseData": "revoke_forbidden_response",
    "RevokeUnprocessableEntityResponseData": "revoke_unprocessable_entity_response",
}

_REBUILD_NAMES = frozenset(
    {
        "AcceptInvitationRequest",
        "CommandReceipt",
        "ChangeMemberRoleRequest",
        "CreateWorkspaceRequest",
        "CreateWorkspaceResponse",
        "CreateWorkspaceResponseReply",
        "EraseWorkspaceRequest",
        "InviteMemberRequest",
        "IssueApiKeyRequest",
        "IssueApiKeyResponse",
        "IssueApiKeyResponseReply",
        "RemoveMemberRequest",
        "RenameWorkspaceRequest",
        "RevokeApiKeyRequest",
        "RevokeInvitationRequest",
        "GetKeysWorkspacesResponse",
        "GetKeysWorkspacesResponseApiKeysValue",
        "GetKeysWorkspacesResponseOauthClientsValue",
        "GetMembersWorkspacesResponse",
        "GetMembersWorkspacesResponseInvitationsValue",
        "ProposeChangeSheetRequest",
        "ProposeChangeSheetAdsResponse",
        "GetChangeSheetAdsResponse",
        "ApproveAdChangeRequest",
        "ConfigureAdAccountWritesRequest",
        "ConnectAdAccountRequest",
        "ConnectAdAccountResponse",
        "ConnectAdAccountResponseReply",
        "DisconnectAdAccountRequest",
        "ProposeAdChangeRequest",
        "ProposeAdChangeResponse",
        "ProposeAdChangeResponseReply",
        "RejectAdChangeRequest",
        "RollbackAdChangeRequest",
        "GetAdsResponse",
        "GetAdsResponseAccountsValue",
        "GetAdsResponseProposalsValue",
        "WatchAdsResponse",
        "OrganicAccountsAnalyticsResponse",
        "PaidAdsAnalyticsResponse",
        "GetDeltaAnalyticsResponse",
        "OrganicPostsAnalyticsReadyResponse",
        "AnalyticsBackfillPendingResponse",
        "GetAnalyticsResponse",
        "GetAnalyticsResponseOrganicPostsValue",
        "CancelPostRequest",
        "CreatePostRequest",
        "CreatePostResponse",
        "CreatePostResponseReply",
        "RetryTargetPostsResponse",
        "ValidatePostRequest",
        "ValidatePostRequestPartsItem",
        "ValidatePostRequestTargetsItem",
        "ValidatePostsResponse",
        "ReviewPostRequest",
        "SchedulePostRequest",
        "SubmitPostForReviewRequest",
        "UpdatePostRequest",
        "GetPostsResponse",
        "GetPostsResponsePostsValue",
        "WatchPostsResponse",
        "CancelSubscriptionRequest",
        "ConfigureXGuardrailRequest",
        "RemovePaymentMethodRequest",
        "GetUsageBillingResponse",
        "GetEntitlementsBillingResponse",
        "CapabilitiesEnvelope",
        "ConfigureQueueSlotsRequest",
        "GetSlotsQueuesResponse",
        "GetSlotsQueuesResponseSlotsItem",
        "CreateConnectSessionRequest",
        "CreateConnectSessionsResponse",
        "GetConnectSessionsResponse",
        "FinalizeConnectSessionRequest",
        "FinalizeConnectSessionsResponse",
        "BlueskyAppPasswordConnectRequest",
        "ConnectBlueskyAppPasswordConnectionsResponse",
        "ConnectSocialAccountRequest",
        "ConnectSocialAccountResponse",
        "ConnectSocialAccountResponseReply",
        "CreateConnectLinkRequest",
        "CreateConnectLinkResponse",
        "CreateConnectLinkResponseReply",
        "DisconnectSocialAccountRequest",
        "RevokeConnectLinkRequest",
        "SetXAnalyticsOptInRequest",
        "GetConnectionsResponse",
        "GetConnectionsResponseConnectLinksValue",
        "GetConnectionsResponseConnectionsValue",
        "WatchConnectionsResponse",
        "CreateReviewBatchRequest",
        "CreateReviewBatchResponse",
        "CreateReviewBatchResponseReply",
        "RecordReviewDecisionRequest",
        "RevokeReviewBatchRequest",
        "GetReviewsResponse",
        "GetReviewsResponseBatchesValue",
        "DeleteMediaAssetRequest",
        "MarkMediaReadyRequest",
        "IngestMediaFromUrlRequest",
        "FromUrlMediaResponse",
        "InitiateMediaUploadRequest",
        "InitiateUploadMediaResponse",
        "AbortUploadMediaResponse",
        "CompleteMediaUploadRequest",
        "CompleteMediaUploadRequestPartsItem",
        "CompleteUploadMediaResponse",
        "ResignMediaPartsRequest",
        "ResignUploadPartsMediaResponse",
        "ResignUploadPartsMediaResponseData",
        "ReserveMediaUploadRequest",
        "ReserveMediaUploadResponse",
        "ReserveMediaUploadResponseReply",
        "ListProfilesResponse",
        "CreateProfileRequest",
        "CreateProfilesResponse",
        "GetProfilesResponse",
        "UpsertProfileBody",
        "UpsertByExternalIdProfilesResponse",
        "RegisterWebhookEndpointRequest",
        "RegisterWebhookEndpointResponse",
        "RegisterWebhookEndpointResponseReply",
        "RevokeWebhookEndpointRequest",
        "ReplayDeliveryWebhooksResponse",
        "SendTestWebhookRequest",
        "SendTestWebhooksResponse",
        "ListWebhooksResponse",
        "ListWebhooksResponseEndpointsValue",
        "RejectChangeSheetRequest",
        "AdAccountSafety",
        "UpdateAdAccountSafetyRequest",
        "AdConnectSession",
        "CreateAdConnectSessionRequest",
        "ApprovePostResponse",
        "ForbiddenErrorBody_Forbidden",
        "ForbiddenErrorBody_HumanSessionRequired",
        "UnprocessableEntityErrorBody_PostNotFound",
        "UnprocessableEntityErrorBody_PostNotEditable",
        "UnprocessableEntityErrorBody_EmptyPostParts",
        "UnprocessableEntityErrorBody_EmptyPostTargets",
        "UnprocessableEntityErrorBody_ConsistencyTimeout",
        "UnprocessableEntityErrorBody_CommandIdReused",
        "AcceptInvitationInput",
        "StreamCommit",
        "ChangeMemberRoleInput",
        "CreateWorkspaceInput",
        "EraseWorkspaceInput",
        "InviteMemberInput",
        "IssueApiKeyInput",
        "RemoveMemberInput",
        "RenameWorkspaceInput",
        "RevokeApiKeyInput",
        "RevokeInvitationInput",
        "AdChangeSheet",
        "ApproveAdChangeInput",
        "ConfigureAdAccountWritesInput",
        "ConnectAdAccountInput",
        "DisconnectAdAccountInput",
        "ProposeAdChangeInput",
        "RejectAdChangeInput",
        "RollbackAdChangeInput",
        "AdSpendCeiling",
        "OrganicAccountMetricSnapshot",
        "PaginationMeta",
        "PaidAdDailyMetric",
        "AnalyticsDeltaPage",
        "OrganicPostMetricSnapshot",
        "AdPerformanceRow",
        "CancelPostInput",
        "CreatePostInput",
        "CreatePostInputPartsItem",
        "CreatePostInputTargetsItem",
        "LinkedInOptions",
        "XOptions",
        "InstagramOptions",
        "FacebookOptions",
        "TikTokOptions",
        "YouTubeOptions",
        "ThreadsOptions",
        "BlueskyOptions",
        "LinkedInMention",
        "RetryPostTargetResponse",
        "ValidatePostResponse",
        "ValidatePostResponseIssuesItem",
        "ValidatePostResponseWarningsItem",
        "ReviewPostInput",
        "SchedulePostInput",
        "SubmitPostForReviewInput",
        "UpdatePostInput",
        "UpdatePostInputPartsItem",
        "UpdatePostInputTargetsItem",
        "CancelSubscriptionInput",
        "ConfigureXGuardrailInput",
        "RemovePaymentMethodInput",
        "UsageSummary",
        "CapabilitiesResponse",
        "CapabilitiesResponseAds",
        "CapabilitiesResponseSocial",
        "AdNetworkCapability",
        "SocialPlatformCapability",
        "ConfigureQueueSlotsInput",
        "ConfigureQueueSlotsInputSlotsItem",
        "ConnectSession",
        "ConnectSessionCandidatesItem",
        "BlueskyConnection",
        "ConnectSocialAccountInput",
        "CreateConnectLinkInput",
        "DisconnectSocialAccountInput",
        "RevokeConnectLinkInput",
        "SetXAnalyticsOptInInput",
        "CreateReviewBatchInput",
        "RecordReviewDecisionInput",
        "RevokeReviewBatchInput",
        "DeleteMediaAssetInput",
        "MarkMediaReadyInput",
        "MediaUploadStatus",
        "InitiateMediaUploadResponse",
        "InitiateMediaUploadResponsePartsItem",
        "ReserveMediaUploadInput",
        "Profile",
        "RegisterWebhookEndpointInput",
        "RevokeWebhookEndpointInput",
        "ReplayWebhookDeliveryResponse",
        "TestWebhookDeliveryResponse",
        "HumanSessionRequiredEncoded",
        "PostNotFoundEncoded",
        "PostNotEditableEncoded",
        "EmptyPostPartsEncoded",
        "EmptyPostTargetsEncoded",
        "CommandIdReusedEncoded",
        "WorkspaceNotActiveEncoded",
        "InvitationNotFoundEncoded",
        "MemberAlreadyExistsEncoded",
        "MemberNotFoundEncoded",
        "LastOwnerRequiredEncoded",
        "WorkspaceAlreadyExistsEncoded",
        "ApiKeyAlreadyExistsEncoded",
        "EmptyKeyScopesEncoded",
        "ApiKeyNotFoundEncoded",
        "AdAccountNotFoundEncoded",
        "ProposalNotFoundEncoded",
        "ProposalNotPendingEncoded",
        "AdAccountNotApprovedForWritesEncoded",
        "AdAccountCurrencyUnknownEncoded",
        "AdSpendCeilingExceededEncoded",
        "AdAccountDisconnectedErrorEncoded",
        "InvalidSpendCeilingEncoded",
        "ProposalAlreadyExistsEncoded",
        "ProposalNotVerifiedEncoded",
        "PostAlreadyExistsEncoded",
        "PostCannotScheduleEncoded",
        "BillingNotActiveEncoded",
        "ActiveSubscriptionBlocksCardRemovalEncoded",
        "ConnectLinkAlreadyExistsEncoded",
        "ConnectionNotFoundEncoded",
        "ConnectLinkNotFoundEncoded",
        "ConnectionDisconnectedEncoded",
        "XPlatformOnlyEncoded",
        "ReviewBatchAlreadyExistsEncoded",
        "ReviewBatchEmptyEncoded",
        "ReviewBatchNotFoundEncoded",
        "ReviewBatchClosedEncoded",
        "ReviewBatchExpiredEncoded",
        "InvalidReviewTokenEncoded",
        "PostNotInReviewBatchEncoded",
        "MediaNotFoundEncoded",
        "MediaAlreadyDeletedEncoded",
        "MediaAlreadyExistsEncoded",
        "WebhookAlreadyExistsEncoded",
        "EmptyWebhookEventsEncoded",
        "WebhookNotFoundEncoded",
    }
)

_INTERNAL_NAMES = frozenset(
    {
        "NotSignedInEncodedData",
        "AcceptInvitationForbiddenResponseData",
        "AcceptInvitationUnprocessableEntityResponseData",
        "ChangeMemberRoleForbiddenResponseData",
        "ChangeMemberRoleUnprocessableEntityResponseData",
        "CreateForbiddenResponseData",
        "WorkspacesCreateUnprocessableEntityResponseData",
        "EraseForbiddenResponseData",
        "EraseUnprocessableEntityResponseData",
        "InviteMemberForbiddenResponseData",
        "InviteMemberUnprocessableEntityResponseData",
        "IssueApiKeyForbiddenResponseData",
        "IssueApiKeyUnprocessableEntityResponseData",
        "RemoveMemberForbiddenResponseData",
        "RemoveMemberUnprocessableEntityResponseData",
        "ForbiddenEncodedData",
        "RenameUnprocessableEntityResponseData",
        "RevokeApiKeyForbiddenResponseData",
        "RevokeApiKeyUnprocessableEntityResponseData",
        "RevokeInvitationForbiddenResponseData",
        "RevokeInvitationUnprocessableEntityResponseData",
        "ConsistencyTimeoutEncodedData",
        "ApiBadRequestErrorEncodedData",
        "ApiUnauthorizedErrorEncodedData",
        "ApiForbiddenErrorEncodedData",
        "ApiNotFoundErrorEncodedData",
        "ApiConflictErrorEncodedData",
        "ApiServiceUnavailableErrorEncodedData",
        "ApproveChangeForbiddenResponseData",
        "ApproveChangeUnprocessableEntityResponseData",
        "ConfigureWritesForbiddenResponseData",
        "ConfigureWritesUnprocessableEntityResponseData",
        "ConnectAccountUnprocessableEntityResponseData",
        "DisconnectAccountForbiddenResponseData",
        "DisconnectAccountUnprocessableEntityResponseData",
        "ProposeChangeUnprocessableEntityResponseData",
        "RejectChangeForbiddenResponseData",
        "RejectChangeUnprocessableEntityResponseData",
        "RollbackChangeForbiddenResponseData",
        "RollbackChangeUnprocessableEntityResponseData",
        "CancelUnprocessableEntityResponseData",
        "PostsCreateUnprocessableEntityResponseData",
        "ReviewForbiddenResponseData",
        "ReviewUnprocessableEntityResponseData",
        "ScheduleForbiddenResponseData",
        "ScheduleUnprocessableEntityResponseData",
        "SubmitForReviewUnprocessableEntityResponseData",
        "UpdateUnprocessableEntityResponseData",
        "CancelSubscriptionForbiddenResponseData",
        "CancelSubscriptionUnprocessableEntityResponseData",
        "ConfigureXGuardrailForbiddenResponseData",
        "ConfigureXGuardrailUnprocessableEntityResponseData",
        "RemovePaymentMethodForbiddenResponseData",
        "RemovePaymentMethodUnprocessableEntityResponseData",
        "ConfigureSlotsUnprocessableEntityResponseData",
        "ConnectForbiddenResponseData",
        "ConnectUnprocessableEntityResponseData",
        "CreateConnectLinkForbiddenResponseData",
        "CreateConnectLinkUnprocessableEntityResponseData",
        "DisconnectForbiddenResponseData",
        "DisconnectUnprocessableEntityResponseData",
        "RevokeConnectLinkForbiddenResponseData",
        "RevokeConnectLinkUnprocessableEntityResponseData",
        "SetXAnalyticsOptInForbiddenResponseData",
        "SetXAnalyticsOptInUnprocessableEntityResponseData",
        "CreateBatchUnprocessableEntityResponseData",
        "RecordDecisionUnprocessableEntityResponseData",
        "RevokeBatchUnprocessableEntityResponseData",
        "DeleteUnprocessableEntityResponseData",
        "MarkReadyUnprocessableEntityResponseData",
        "ReserveUploadUnprocessableEntityResponseData",
        "RegisterForbiddenResponseData",
        "RegisterUnprocessableEntityResponseData",
        "RevokeForbiddenResponseData",
        "RevokeUnprocessableEntityResponseData",
    }
)

__all__ = [name for name in _MODEL_TO_MODULE if name not in _INTERNAL_NAMES]

_rebuilt = False


class _CompletionState(threading.local):
    def __init__(self):
        self.pending = []
        self.running = False


_completion = _CompletionState()
_unsettled: typing.List[typing.Any] = []


def _load(name):
    module = _MODEL_TO_MODULE.get(name)
    if module is None:
        return None
    obj = getattr(importlib.import_module("." + module, __name__), name)
    globals()[name] = obj
    return obj


def _rebuild(cls, ns):
    """Rebuild ``cls``, loading on demand whatever its forward refs still need.

    A deferred model can forward-reference a name that is not itself a
    BaseModel — a module-level ``Union`` alias is the common case — and
    no amount of rebuilding the BaseModels brings that alias into ``ns``.
    Pydantic names the one it is missing, so load exactly that and retry
    rather than eagerly importing every model, which is the cost this
    module exists to avoid.

    ``PydanticUndefinedAnnotation`` carries ``.name``; the ``name in ns``
    guard is what terminates the loop, since ``_load`` either adds the
    name or there is nothing more to try. The bound on the iteration count
    is a second belt: it holds even if a future pydantic reports a name
    that never equals the key inserted for it, which would otherwise hang
    an SDK rather than fail it.
    """
    for _ in range(len(_MODEL_TO_MODULE) + 1):
        try:
            # _types_namespace is mandatory: pydantic resolves forward refs
            # against caller-frame locals by default, but we're calling from
            # inside a helper — the names live in this module's globals.
            cls.model_rebuild(_types_namespace=ns)
            return
        except pydantic.PydanticUndefinedAnnotation as missing:
            name = missing.name
            if name in ns:
                return
            try:
                obj = _load(name)
            except Exception:
                return
            if obj is None:
                return
            ns[name] = obj
        except Exception:
            return


def _ensure_rebuilt():
    """Resolve forward refs across every BaseModel in one batched pass.

    Individual model files import their cross-references inside a
    ``TYPE_CHECKING`` block, so at runtime each file's globals contain
    only itself. ``model_rebuild()`` walks the call stack to find
    forward-ref names — calling it from this module once every
    BaseModel has been loaded into our globals is what lets pydantic
    resolve circular refs (the same shape the prior eager-import form
    relied on). Enums, Union types, and error models stay lazy until a
    rebuild asks for one.
    """
    global _rebuilt
    if _rebuilt:
        return
    _rebuilt = True
    for name in _REBUILD_NAMES:
        if name not in globals():
            try:
                _load(name)
            except Exception:
                pass
    ns = dict(_BUILTIN_NAMESPACE)
    ns.update(globals())
    for name in _REBUILD_NAMES:
        cls = globals().get(name)
        if cls is None:
            continue
        _rebuild(cls, ns)


def _complete_models(*classes):
    """Finish the models of an import cycle, called from the bottom of each model's own file.

    A model in a cycle defers its partners to ``TYPE_CHECKING``, so imported by its own submodule
    path it is left half-built and the first ``model_validate`` raises "not fully defined". This
    loads the partners its references name, through ``_rebuild``, and rebuilds every class the
    files it pulled in handed over, so one cycle completes without loading the rest of the package.
    A file imported while a completion is running on the same thread only queues its classes; the
    outermost call settles them all. Each thread completes what it imported itself, so no thread
    waits on another while holding a module's import lock. A class that could not finish yet,
    because a union alias it names was still mid-import, is kept and retried by the next outermost
    call.
    """
    pending = _completion.pending
    pending.extend(classes)
    if _completion.running:
        return
    _completion.running = True
    try:
        ns = dict(_BUILTIN_NAMESPACE)
        ns.update(globals())
        while _unsettled:
            try:
                pending.append(_unsettled.pop())
            except IndexError:
                break
        while pending:
            settled = []
            while pending:
                cls = pending.pop()
                if not (isinstance(cls, type) and issubclass(cls, pydantic.BaseModel)):
                    continue
                ns.setdefault(cls.__name__, cls)
                settled.append(cls)
                _rebuild(cls, ns)
            for cls in settled:
                if not cls.__pydantic_complete__:
                    _rebuild(cls, ns)
                if not cls.__pydantic_complete__:
                    _unsettled.append(cls)
    finally:
        _completion.running = False


def __getattr__(name):
    if name not in _MODEL_TO_MODULE:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
    obj = _load(name)
    if name in _REBUILD_NAMES:
        _ensure_rebuilt()
    return obj


def __dir__():
    return sorted(set(globals()).union(_MODEL_TO_MODULE))
