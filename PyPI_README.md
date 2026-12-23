# Peal Python SDK 1.0.0<a id="peal-python-sdk-100"></a>

Welcome to the Peal SDK documentation. This guide will help you get started with integrating and using the Peal SDK in your project.

## Versions<a id="versions"></a>

- API version: `2.0.0`
- SDK version: `1.0.0`
- Authors: Peal Team
- Homepage: [https://peal.social](https://peal.social)

## About the API<a id="about-the-api"></a>

Open-source social media scheduling (8 networks) and Meta/Google Ads control plane for teams and AI agents.

## Table of Contents<a id="table-of-contents"></a>

- [Setup & Configuration](#setup--configuration)
  - [Supported Language Versions](#supported-language-versions)
  - [Installation](#installation)
- [Authentication](#authentication)
  - [Access Token Authentication](#access-token-authentication)
- [Environments](#environments)
  - [Setting an Environment](#setting-an-environment)
- [Setting a Custom Timeout](#setting-a-custom-timeout)
- [Sample Usage](#sample-usage)
- [Services](#services)
- [Models](#models)
  - [Using Union Types](#using-union-types)
- [License](#license)

# Setup & Configuration<a id="setup--configuration"></a>

## Supported Language Versions<a id="supported-language-versions"></a>

This SDK is compatible with the following versions: `Python >= 3.9`

## Installation<a id="installation"></a>

To get started with the SDK, we recommend installing using `pip`:

```bash
pip install peal-social
```

If you are using Python 3, you can use `pip3` instead:

```bash
pip3 install peal-social
```

## Disabling Redirects<a id="disabling-redirects"></a>

By default, the SDK follows HTTP redirects (3xx responses) automatically. Pass
`follow_redirects=False` to get the redirect response back as-is instead:

```python
client = Peal(follow_redirects=False)
```

This can also be changed later with `client.set_follow_redirects(False)`.

## Logging<a id="logging"></a>

The SDK is silent by default. Pass a standard library `logging.Logger` as `logger` to log
every outgoing request and its response (method, URL, status, and duration):

```python
import logging

logger = logging.getLogger("Peal")
logger.setLevel(logging.INFO)
logger.addHandler(logging.StreamHandler())

client = Peal(logger=logger)
```

This can also be changed later with `client.set_logging(logger)`.

`Authorization` and `Cookie` header values are always redacted in logged output, regardless
of the logger's own configuration.

## Authentication<a id="authentication"></a>

### Access Token Authentication<a id="access-token-authentication"></a>

The Peal API uses an Access Token for authentication.

This token must be provided to authenticate your requests to the API.

#### Setting the Access Token<a id="setting-the-access-token"></a>

When you initialize the SDK, you can set the access token as follows:

```py
Peal(
    token="YOUR_TOKEN",
    timeout=10
)
```

If you need to set or update the access token after initializing the SDK, you can use:

```py
sdk.set_access_token("YOUR_ACCESS_TOKEN")
```

## Environments<a id="environments"></a>

The SDK supports different environments for various stages of development and deployment.

Here are the available environments:

```py
DEFAULT = "https://api.peal.social"
PRODUCTION = "https://api.peal.social"
LOCAL = "http://127.0.0.1:4000"
```

## Setting an Environment<a id="setting-an-environment"></a>

To configure the SDK to use a specific environment, you can set the base URL as follows:

```py
from peal_social import PealEnvironment

sdk.set_base_url(PealEnvironment.Production.value)
```

## Setting a Custom Timeout<a id="setting-a-custom-timeout"></a>

You can set a custom timeout for the SDK's HTTP requests as follows:

```py
from peal_social import Peal

sdk = Peal(timeout=10)
```

# Sample Usage<a id="sample-usage"></a>

Below is a comprehensive example demonstrating how to authenticate and call a simple endpoint:

```py
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.posts.create(
    command_id="cmd_create_post_q4_launch",
    consistency="strong",
    input={
        "idempotency_key": "release_2026_12_15",
        "parts": [
            {
                "media_ids": [
                    "med_img_03"
                ],
                "text": "Our winter blend is back."
            }
        ],
        "post_id": "post_q4_launch",
        "targets": [
            {
                "platform": "linkedin",
                "social_account_id": "conn_li_northstar",
                "target_id": "tgt_li_01"
            },
            {
                "platform": "x",
                "social_account_id": "conn_x_northstar",
                "target_id": "tgt_x_01"
            },
            {
                "platform": "bluesky",
                "social_account_id": "conn_bsky_northstar",
                "target_id": "tgt_bsky_01"
            }
        ],
        "title": "Peal V2 Launch Announcement",
        "workspace_id": "ws_northstar"
    },
)
```

# Async Usage<a id="async-usage"></a>

The SDK includes an Async Client for making asynchronous API requests. This is useful for applications that need non-blocking operations, like web servers or apps with a graphical user interface.

```py
import asyncio

from peal_social import AsyncPeal
from peal_social.environment import PealEnvironment

client = AsyncPeal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)


async def main() -> None:
    await client.posts.create(
        command_id="cmd_create_post_q4_launch",
        consistency="strong",
        input={
            "idempotency_key": "release_2026_12_15",
            "parts": [
                {
                    "media_ids": [
                        "med_img_03"
                    ],
                    "text": "Our winter blend is back."
                }
            ],
            "post_id": "post_q4_launch",
            "targets": [
                {
                    "platform": "linkedin",
                    "social_account_id": "conn_li_northstar",
                    "target_id": "tgt_li_01"
                },
                {
                    "platform": "x",
                    "social_account_id": "conn_x_northstar",
                    "target_id": "tgt_x_01"
                },
                {
                    "platform": "bluesky",
                    "social_account_id": "conn_bsky_northstar",
                    "target_id": "tgt_bsky_01"
                }
            ],
            "title": "Peal V2 Launch Announcement",
            "workspace_id": "ws_northstar"
        },
    )


asyncio.run(main())
```

## Services<a id="services"></a>

The SDK provides various services to interact with the API.

<details> 
<summary>Below is a list of all available services:</summary>

| Name             |
| :--------------- |
| workspaces       |
| ads              |
| analytics        |
| posts            |
| billing          |
| capabilities     |
| queues           |
| connect_sessions |
| connections      |
| reviews          |
| media            |
| profiles         |
| webhooks         |

</details>

## Models<a id="models"></a>

The SDK includes several models that represent the data structures used in API requests and responses. These models help in organizing and managing the data efficiently.

<details> 
<summary>Below is a list of all available models:</summary>

| Name                                         | Description                                                                                                                                                                              |
| :------------------------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| AcceptInvitationRequest                      | Accept an invitation                                                                                                                                                                     |
| CommandReceipt                               | What a write returns. Pass `stream` and `version` to a read to be sure it includes this write.                                                                                           |
| ChangeMemberRoleRequest                      | Change a member's role                                                                                                                                                                   |
| CreateWorkspaceRequest                       | Create a workspace                                                                                                                                                                       |
| CreateWorkspaceResponse                      | Commit receipt and typed reply returned by CreateWorkspace.                                                                                                                              |
| EraseWorkspaceRequest                        | Delete a workspace                                                                                                                                                                       |
| InviteMemberRequest                          | Invite a member                                                                                                                                                                          |
| IssueApiKeyRequest                           | Create an API key                                                                                                                                                                        |
| IssueApiKeyResponse                          | Commit receipt and typed reply returned by IssueApiKey.                                                                                                                                  |
| RemoveMemberRequest                          | Remove a member                                                                                                                                                                          |
| RenameWorkspaceRequest                       | Update a workspace                                                                                                                                                                       |
| RevokeApiKeyRequest                          | Revoke an API key                                                                                                                                                                        |
| RevokeInvitationRequest                      | Revoke an invitation                                                                                                                                                                     |
| GetKeysWorkspacesResponse                    |                                                                                                                                                                                          |
| GetMembersWorkspacesResponse                 |                                                                                                                                                                                          |
| ProposeChangeSheetRequest                    | Agent or team member Change Sheet proposal (always created in `pendingApproval`, never self-approved).                                                                                   |
| ProposeChangeSheetAdsResponse                |                                                                                                                                                                                          |
| GetChangeSheetAdsResponse                    |                                                                                                                                                                                          |
| ApproveAdChangeRequest                       | Approve an ad change                                                                                                                                                                     |
| ConfigureAdAccountWritesRequest              | Set ad account limits                                                                                                                                                                    |
| ConnectAdAccountRequest                      | Connect an ad account                                                                                                                                                                    |
| ConnectAdAccountResponse                     | Commit receipt and typed reply returned by ConnectAdAccount.                                                                                                                             |
| DisconnectAdAccountRequest                   | Disconnect an ad account                                                                                                                                                                 |
| ProposeAdChangeRequest                       | Propose an ad change                                                                                                                                                                     |
| ProposeAdChangeResponse                      | Commit receipt and typed reply returned by ProposeAdChange.                                                                                                                              |
| RejectAdChangeRequest                        | Reject an ad change                                                                                                                                                                      |
| RollbackAdChangeRequest                      | Undo an ad change                                                                                                                                                                        |
| GetAdsResponse                               |                                                                                                                                                                                          |
| WatchAdsResponse                             |                                                                                                                                                                                          |
| OrganicAccountsAnalyticsResponse             | Strictly organic account-level analytics snapshots.                                                                                                                                      |
| PaidAdsAnalyticsResponse                     | Strictly paid ad campaign/adset/ad daily metrics (requires `ads:read` scope).                                                                                                            |
| GetDeltaAnalyticsResponse                    |                                                                                                                                                                                          |
| OrganicPostsAnalyticsReadyResponse           | Strictly organic post-level analytics snapshots (unavailable metrics are null).                                                                                                          |
| AnalyticsBackfillPendingResponse             | HTTP 202 response indicating initial analytics backfill is in progress.                                                                                                                  |
| GetAnalyticsResponse                         |                                                                                                                                                                                          |
| CancelPostRequest                            | Cancel a post                                                                                                                                                                            |
| CreatePostRequest                            | Create a post                                                                                                                                                                            |
| CreatePostResponse                           | Commit receipt and typed reply returned by CreatePost.                                                                                                                                   |
| RetryTargetPostsResponse                     |                                                                                                                                                                                          |
| ValidatePostRequest                          | Pre-flight validation payload checked against platform text, media, disclosure, and billing rules.                                                                                       |
| ValidatePostsResponse                        |                                                                                                                                                                                          |
| ReviewPostRequest                            | Review a post                                                                                                                                                                            |
| SchedulePostRequest                          | Schedule a post                                                                                                                                                                          |
| SubmitPostForReviewRequest                   | Send a post for review                                                                                                                                                                   |
| UpdatePostRequest                            | Update a post                                                                                                                                                                            |
| GetPostsResponse                             |                                                                                                                                                                                          |
| WatchPostsResponse                           |                                                                                                                                                                                          |
| CancelSubscriptionRequest                    | Cancel the subscription                                                                                                                                                                  |
| ConfigureXGuardrailRequest                   | Set X spending                                                                                                                                                                           |
| RemovePaymentMethodRequest                   | Remove the saved card                                                                                                                                                                    |
| GetUsageBillingResponse                      |                                                                                                                                                                                          |
| GetEntitlementsBillingResponse               |                                                                                                                                                                                          |
| CapabilitiesEnvelope                         | Envelope wrapping live platform capabilities.                                                                                                                                            |
| ConfigureQueueSlotsRequest                   | Set queue slots                                                                                                                                                                          |
| GetSlotsQueuesResponse                       |                                                                                                                                                                                          |
| CreateConnectSessionRequest                  | Request payload to mint a short-lived social `/connect/:token` OAuth session.                                                                                                            |
| CreateConnectSessionsResponse                |                                                                                                                                                                                          |
| GetConnectSessionsResponse                   |                                                                                                                                                                                          |
| FinalizeConnectSessionRequest                | Request payload to finalize headless page/account selection.                                                                                                                             |
| FinalizeConnectSessionsResponse              |                                                                                                                                                                                          |
| BlueskyAppPasswordConnectRequest             | Request payload to connect a Bluesky account via an App Password.                                                                                                                        |
| ConnectBlueskyAppPasswordConnectionsResponse |                                                                                                                                                                                          |
| ConnectSocialAccountRequest                  | Connect a social account                                                                                                                                                                 |
| ConnectSocialAccountResponse                 | Commit receipt and typed reply returned by ConnectSocialAccount.                                                                                                                         |
| CreateConnectLinkRequest                     | Create a client connect link                                                                                                                                                             |
| CreateConnectLinkResponse                    | Commit receipt and typed reply returned by CreateConnectLink.                                                                                                                            |
| DisconnectSocialAccountRequest               | Disconnect a social account                                                                                                                                                              |
| RevokeConnectLinkRequest                     | Revoke a client connect link                                                                                                                                                             |
| SetXAnalyticsOptInRequest                    | Turn X analytics on or off                                                                                                                                                               |
| GetConnectionsResponse                       |                                                                                                                                                                                          |
| WatchConnectionsResponse                     |                                                                                                                                                                                          |
| CreateReviewBatchRequest                     | Create a review batch                                                                                                                                                                    |
| CreateReviewBatchResponse                    | Commit receipt and typed reply returned by CreateReviewBatch.                                                                                                                            |
| RecordReviewDecisionRequest                  | Record a review decision                                                                                                                                                                 |
| RevokeReviewBatchRequest                     | Revoke a review batch                                                                                                                                                                    |
| GetReviewsResponse                           |                                                                                                                                                                                          |
| DeleteMediaAssetRequest                      | Delete media                                                                                                                                                                             |
| MarkMediaReadyRequest                        | Confirm an upload                                                                                                                                                                        |
| IngestMediaFromUrlRequest                    | Request payload to register/ingest media from an SSRF-checked public HTTPS URL.                                                                                                          |
| FromUrlMediaResponse                         |                                                                                                                                                                                          |
| InitiateMediaUploadRequest                   | Request payload to initiate a direct presigned single PUT or S3 multipart upload.                                                                                                        |
| InitiateUploadMediaResponse                  |                                                                                                                                                                                          |
| AbortUploadMediaResponse                     |                                                                                                                                                                                          |
| CompleteMediaUploadRequest                   | Payload completing a single PUT or S3 multipart media upload.                                                                                                                            |
| CompleteUploadMediaResponse                  |                                                                                                                                                                                          |
| ResignMediaPartsRequest                      | Part numbers requiring fresh presigned S3 upload URLs.                                                                                                                                   |
| ResignUploadPartsMediaResponse               |                                                                                                                                                                                          |
| ReserveMediaUploadRequest                    | Reserve a media file                                                                                                                                                                     |
| ReserveMediaUploadResponse                   | Commit receipt and typed reply returned by ReserveMediaUpload.                                                                                                                           |
| ListProfilesResponse                         |                                                                                                                                                                                          |
| CreateProfileRequest                         | Payload for creating a multi-tenant customer profile.                                                                                                                                    |
| CreateProfilesResponse                       |                                                                                                                                                                                          |
| GetProfilesResponse                          |                                                                                                                                                                                          |
| UpsertProfileBody                            | Payload for idempotent upsert of a customer profile by `externalId`.                                                                                                                     |
| UpsertByExternalIdProfilesResponse           |                                                                                                                                                                                          |
| RegisterWebhookEndpointRequest               | Add a webhook                                                                                                                                                                            |
| RegisterWebhookEndpointResponse              | Commit receipt and typed reply returned by RegisterWebhookEndpoint.                                                                                                                      |
| RevokeWebhookEndpointRequest                 | Remove a webhook                                                                                                                                                                         |
| ReplayDeliveryWebhooksResponse               |                                                                                                                                                                                          |
| SendTestWebhookRequest                       | Optional event type override when sending a synthetic test webhook ping.                                                                                                                 |
| SendTestWebhooksResponse                     |                                                                                                                                                                                          |
| ListWebhooksResponse                         |                                                                                                                                                                                          |
| RejectChangeSheetRequest                     | Optional reason when rejecting a proposed Change Sheet.                                                                                                                                  |
| AdAccountSafety                              | Active spend ceilings and write-approval status for a connected ad account.                                                                                                              |
| UpdateAdAccountSafetyRequest                 | Human-owner safety ceiling configuration for a connected ad account in its native ISO-4217 currency.                                                                                     |
| AdConnectSession                             | Short-lived interactive paid ad account OAuth connect session.                                                                                                                           |
| CreateAdConnectSessionRequest                | Human-session request to start an interactive paid ad account OAuth session.                                                                                                             |
| ApprovePostResponse                          | Interactive human approval confirmation for a YouTube or review-gated post.                                                                                                              |
| ConsistencyMode                              | `strong` waits until lists include this change. `eventual` returns right away.                                                                                                           |
| AcceptInvitationInput                        |                                                                                                                                                                                          |
| StreamCommit                                 | Individual event stream commit entry inside a CommandReceipt.                                                                                                                            |
| ChangeMemberRoleInput                        |                                                                                                                                                                                          |
| WorkspaceRole                                | A workspace member's role: owner, editor, or approver.                                                                                                                                   |
| CreateWorkspaceInput                         |                                                                                                                                                                                          |
| EraseWorkspaceInput                          |                                                                                                                                                                                          |
| InviteMemberInput                            |                                                                                                                                                                                          |
| IssueApiKeyInput                             |                                                                                                                                                                                          |
| ApiScope                                     | Scoped permission granted to an API key or MCP OAuth token. Destructive billing and ad spend approvals remain human-only.                                                                |
| RemoveMemberInput                            |                                                                                                                                                                                          |
| RenameWorkspaceInput                         |                                                                                                                                                                                          |
| RevokeApiKeyInput                            |                                                                                                                                                                                          |
| RevokeInvitationInput                        |                                                                                                                                                                                          |
| AdChangeKind                                 | Type of ad change proposed in the human-approved Change Sheet.                                                                                                                           |
| AdNetwork                                    | The ad network.                                                                                                                                                                          |
| AdChangeSheet                                | Paid ads Change Sheet with structured diff, learning-phase flag, and audit trail.                                                                                                        |
| AdChangeStatus                               | Lifecycle state of a Change Sheet proposal.                                                                                                                                              |
| ApproveAdChangeInput                         |                                                                                                                                                                                          |
| ConfigureAdAccountWritesInput                |                                                                                                                                                                                          |
| ConnectAdAccountInput                        |                                                                                                                                                                                          |
| AttributionWindow                            | Explicit paid-ads attribution window attached to every synced performance row so paid and organic metrics are never conflated (`28d_click` retained for persisted decode compatibility). |
| DisconnectAdAccountInput                     |                                                                                                                                                                                          |
| ProposeAdChangeInput                         |                                                                                                                                                                                          |
| RejectAdChangeInput                          |                                                                                                                                                                                          |
| RollbackAdChangeInput                        |                                                                                                                                                                                          |
| AdSpendCeiling                               | Owner-set hard daily and monthly spend caps and delta guardrails on an ad account.                                                                                                       |
| AdAccountStatus                              | Operational and write-approval state of a connected ad account.                                                                                                                          |
| OrganicAccountMetricSnapshot                 | Strictly organic account-level metric snapshot; unavailable platform metrics are always `null`.                                                                                          |
| PaginationMeta                               | Opaque keyset pagination cursor metadata.                                                                                                                                                |
| SocialPlatform                               | One of the 8 social publishing networks natively supported by Peal.                                                                                                                      |
| PaidAdDailyMetric                            | Strictly paid ad daily metric row with explicit attribution window, ISO-4217 currency minor units, and optional organic post correlation.                                                |
| AnalyticsDeltaPage                           | Cursor-based incremental analytics delta page strictly separating organic snapshots and paid ad metrics.                                                                                 |
| OrganicPostMetricSnapshot                    | Strictly organic post metric snapshot; unavailable platform metrics are always `null`, never coerced to `0`.                                                                             |
| AnalyticsGranularity                         | Time grain for a synced analytics snapshot (`day` or `lifetime`).                                                                                                                        |
| AdPerformanceRow                             | Synced paid ad campaign metrics with explicit attribution window and conversion action metadata.                                                                                         |
| CancelPostInput                              |                                                                                                                                                                                          |
| CreatePostInput                              |                                                                                                                                                                                          |
| LinkedInOptions                              | LinkedIn personal profile and company page publishing options.                                                                                                                           |
| XOptions                                     | X publishing options (threads, self-replies, reply controls, disclosures).                                                                                                               |
| InstagramOptions                             | Instagram feed, carousel, Reels, and Stories publishing options.                                                                                                                         |
| FacebookOptions                              | Facebook Page feed, story, and reel publishing options.                                                                                                                                  |
| TikTokOptions                                | TikTok publishing options supporting both Direct Post and Draft/Inbox mode with required creator disclosures.                                                                            |
| YouTubeOptions                               | YouTube video and Shorts publishing options.                                                                                                                                             |
| ThreadsOptions                               | Threads publishing options.                                                                                                                                                              |
| BlueskyOptions                               | Bluesky publishing options (threads, images, preserved link cards, reply gates).                                                                                                         |
| LinkedInMention                              | A LinkedIn organization page mentioned inside a post.                                                                                                                                    |
| LinkedInVisibility                           | LinkedIn post visibility.                                                                                                                                                                |
| XReplySettings                               | Who may reply to an X post besides its author.                                                                                                                                           |
| InstagramFormat                              | Instagram post format: `feed` (image, carousel, or Reel) or `story` (photo/video).                                                                                                       |
| InstagramTrialReel                           | How an Instagram trial reel graduates to followers.                                                                                                                                      |
| FacebookFormat                               | Facebook Page post format: `feed`, `story`, or `reel`.                                                                                                                                   |
| TikTokDeliveryMode                           | `directPost` publishes directly to TikTok; `draftInbox` sends the video to the creator's TikTok inbox so they can attach trending audio or final edits natively.                         |
| TikTokPrivacyLevel                           | TikTok visibility level chosen explicitly by the creator.                                                                                                                                |
| YouTubeLicense                               | YouTube video licence (`youtube` or `creativeCommon`).                                                                                                                                   |
| YouTubePrivacy                               | YouTube video visibility (`public`, `unlisted`, or `private`).                                                                                                                           |
| ThreadsReplyControl                          | Who may reply to a Threads post.                                                                                                                                                         |
| BlueskyContentLabel                          | Self-applied content label for Bluesky media.                                                                                                                                            |
| BlueskyReplies                               | Who may reply to a Bluesky thread.                                                                                                                                                       |
| RetryPostTargetResponse                      | Queued retry confirmation for a single failed delivery target.                                                                                                                           |
| MediaType                                    | Supported media MIME types across Peal's 8 social platforms.                                                                                                                             |
| ValidatePostResponse                         | Pre-flight validation report without mutating state or dispatching upstream calls.                                                                                                       |
| ReviewPostInput                              |                                                                                                                                                                                          |
| SchedulePostInput                            |                                                                                                                                                                                          |
| SubmitPostForReviewInput                     |                                                                                                                                                                                          |
| UpdatePostInput                              |                                                                                                                                                                                          |
| CancelSubscriptionInput                      |                                                                                                                                                                                          |
| ConfigureXGuardrailInput                     |                                                                                                                                                                                          |
| XBillingMode                                 | How a workspace handles X API publishing costs beyond its included monthly standard-post allowance.                                                                                      |
| RemovePaymentMethodInput                     |                                                                                                                                                                                          |
| UsageSummary                                 | Workspace plan tier, connected account volume, and webhook DLQ usage summary.                                                                                                            |
| PlanTier                                     | Peal billing tier: free, pro ($29), agency ($49), scale ($99), or selfHosted ($0).                                                                                                       |
| CapabilitiesResponse                         | Live per-platform capability flags (Cloud PostHog fail-closed; self-host fail-open except gated X Ads).                                                                                  |
| AdNetworkCapability                          | Live capability status, API version, and safety defaults for a paid ad network.                                                                                                          |
| PlatformCapabilityState                      | Platform availability state: `ga_cloud`, `beta_testers`, `byo_only` (bring-your-own OAuth app), or `disabled`.                                                                           |
| SocialPlatformCapability                     | Live capability status, API version, and credential modes for a social platform.                                                                                                         |
| CredentialsMode                              | Credential provisioning mode: managed OAuth app, bring-your-own OAuth credentials, or Bluesky app password.                                                                              |
| ConfigureQueueSlotsInput                     |                                                                                                                                                                                          |
| ConnectSession                               | Short-lived white-label `/connect/:token` social OAuth session.                                                                                                                          |
| BlueskyConnection                            | Connected Bluesky account summary backed by encrypted TokenVault credentials.                                                                                                            |
| ConnectSocialAccountInput                    |                                                                                                                                                                                          |
| SocialLoginKind                              | OAuth flow variant when platform permissions differ (for example LinkedIn personal profile vs. company page).                                                                            |
| CreateConnectLinkInput                       |                                                                                                                                                                                          |
| DisconnectSocialAccountInput                 |                                                                                                                                                                                          |
| RevokeConnectLinkInput                       |                                                                                                                                                                                          |
| SetXAnalyticsOptInInput                      |                                                                                                                                                                                          |
| CreateReviewBatchInput                       |                                                                                                                                                                                          |
| RecordReviewDecisionInput                    |                                                                                                                                                                                          |
| RevokeReviewBatchInput                       |                                                                                                                                                                                          |
| DeleteMediaAssetInput                        |                                                                                                                                                                                          |
| MarkMediaReadyInput                          |                                                                                                                                                                                          |
| MediaUploadStatus                            | Finalized or aborted media upload state.                                                                                                                                                 |
| InitiateMediaUploadResponse                  | Presigned single PUT or S3 multipart upload instructions (zero API buffering).                                                                                                           |
| ReserveMediaUploadInput                      |                                                                                                                                                                                          |
| Profile                                      | Multi-tenant customer profile grouping connected social & ad accounts.                                                                                                                   |
| RegisterWebhookEndpointInput                 |                                                                                                                                                                                          |
| RevokeWebhookEndpointInput                   |                                                                                                                                                                                          |
| ReplayWebhookDeliveryResponse                | Confirmation that a quarantined DLQ webhook delivery was queued for replay.                                                                                                              |
| TestWebhookDeliveryResponse                  | Result of dispatching a synthetic Standard Webhooks test delivery.                                                                                                                       |
| ForbiddenEncoded                             |                                                                                                                                                                                          |
| HumanSessionRequiredEncoded                  |                                                                                                                                                                                          |
| PostNotFoundEncoded                          |                                                                                                                                                                                          |
| PostNotEditableEncoded                       |                                                                                                                                                                                          |
| EmptyPostPartsEncoded                        |                                                                                                                                                                                          |
| EmptyPostTargetsEncoded                      |                                                                                                                                                                                          |
| ConsistencyTimeoutEncoded                    |                                                                                                                                                                                          |
| CommandIdReusedEncoded                       |                                                                                                                                                                                          |
| NotSignedInEncoded                           |                                                                                                                                                                                          |
| ApiBadRequestErrorEncoded                    |                                                                                                                                                                                          |
| ApiUnauthorizedErrorEncoded                  |                                                                                                                                                                                          |
| ApiForbiddenErrorEncoded                     |                                                                                                                                                                                          |
| ApiNotFoundErrorEncoded                      |                                                                                                                                                                                          |
| ApiConflictErrorEncoded                      |                                                                                                                                                                                          |
| ApiServiceUnavailableErrorEncoded            |                                                                                                                                                                                          |
| WorkspaceNotActiveEncoded                    |                                                                                                                                                                                          |
| InvitationNotFoundEncoded                    |                                                                                                                                                                                          |
| MemberAlreadyExistsEncoded                   |                                                                                                                                                                                          |
| MemberNotFoundEncoded                        |                                                                                                                                                                                          |
| LastOwnerRequiredEncoded                     |                                                                                                                                                                                          |
| WorkspaceAlreadyExistsEncoded                |                                                                                                                                                                                          |
| ApiKeyAlreadyExistsEncoded                   |                                                                                                                                                                                          |
| EmptyKeyScopesEncoded                        |                                                                                                                                                                                          |
| ApiKeyNotFoundEncoded                        |                                                                                                                                                                                          |
| ApiErrorCode                                 | Canonical machine-readable Peal API error code.                                                                                                                                          |
| AdAccountNotFoundEncoded                     |                                                                                                                                                                                          |
| ProposalNotFoundEncoded                      |                                                                                                                                                                                          |
| ProposalNotPendingEncoded                    |                                                                                                                                                                                          |
| AdAccountNotApprovedForWritesEncoded         |                                                                                                                                                                                          |
| AdAccountCurrencyUnknownEncoded              |                                                                                                                                                                                          |
| AdSpendCeilingExceededEncoded                |                                                                                                                                                                                          |
| AdAccountDisconnectedErrorEncoded            |                                                                                                                                                                                          |
| InvalidSpendCeilingEncoded                   |                                                                                                                                                                                          |
| ProposalAlreadyExistsEncoded                 |                                                                                                                                                                                          |
| ProposalNotVerifiedEncoded                   |                                                                                                                                                                                          |
| PostAlreadyExistsEncoded                     |                                                                                                                                                                                          |
| PostCannotScheduleEncoded                    |                                                                                                                                                                                          |
| BillingNotActiveEncoded                      |                                                                                                                                                                                          |
| ActiveSubscriptionBlocksCardRemovalEncoded   |                                                                                                                                                                                          |
| ConnectLinkAlreadyExistsEncoded              |                                                                                                                                                                                          |
| ConnectionNotFoundEncoded                    |                                                                                                                                                                                          |
| ConnectLinkNotFoundEncoded                   |                                                                                                                                                                                          |
| ConnectionDisconnectedEncoded                |                                                                                                                                                                                          |
| XPlatformOnlyEncoded                         |                                                                                                                                                                                          |
| ReviewBatchAlreadyExistsEncoded              |                                                                                                                                                                                          |
| ReviewBatchEmptyEncoded                      |                                                                                                                                                                                          |
| ReviewBatchNotFoundEncoded                   |                                                                                                                                                                                          |
| ReviewBatchClosedEncoded                     |                                                                                                                                                                                          |
| ReviewBatchExpiredEncoded                    |                                                                                                                                                                                          |
| InvalidReviewTokenEncoded                    |                                                                                                                                                                                          |
| PostNotInReviewBatchEncoded                  |                                                                                                                                                                                          |
| MediaNotFoundEncoded                         |                                                                                                                                                                                          |
| MediaAlreadyDeletedEncoded                   |                                                                                                                                                                                          |
| MediaAlreadyExistsEncoded                    |                                                                                                                                                                                          |
| WebhookAlreadyExistsEncoded                  |                                                                                                                                                                                          |
| EmptyWebhookEventsEncoded                    |                                                                                                                                                                                          |
| WebhookNotFoundEncoded                       |                                                                                                                                                                                          |

</details>

### Using Union Types<a id="using-union-types"></a>

Union types allow you to specify that a variable can have more than one type. This is particularly useful when a function can accept multiple types of inputs. The Union type hint is used for this purpose.

#### Example Function with Union Types<a id="example-function-with-union-types"></a>

You can call service method with an instance of `TypeA`, `TypeB`, or a dictionary that can be converted to an instance of either type.

```python
# Model Definition<a id="model-definition"></a>
ParamType = Union[TypeA, TypeB]

# Service Method<a id="service-method"></a>
def service_method(param: ParamType):
...

## Usage<a id="usage"></a>
type_a = TypeA(key="value")
type_b = TypeB(key="value")

sdk.service.service_method(type_a)
sdk.service.service_method(type_b)
sdk.service.service_method({"key": "value"})
```

You cannot create an instance of a `Union` type itself. Instead, pass an instance of one of the types in the `Union`, or a dictionary that can be converted to one of those types.

## License<a id="license"></a>

This SDK is licensed under the Apache-2.0 License.

See the [LICENSE](LICENSE) file for more details.
