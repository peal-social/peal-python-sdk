# Reference

## WorkspacesClient

<details><summary><code>client.workspaces.accept_invitation(...)</code></summary>

`POST /v1/AcceptInvitation`

Accept an invitation

#### 🔌 Usage

```python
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
```

</details>

<details><summary><code>client.workspaces.change_member_role(...)</code></summary>

`POST /v1/ChangeMemberRole`

Change a member's role

#### 🔌 Usage

```python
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
```

</details>

<details><summary><code>client.workspaces.create(...)</code></summary>

`POST /v1/CreateWorkspace`

Create a workspace

#### 🔌 Usage

```python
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
```

</details>

<details><summary><code>client.workspaces.erase(...)</code></summary>

`POST /v1/EraseWorkspace`

Delete a workspace

#### 🔌 Usage

```python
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
```

</details>

<details><summary><code>client.workspaces.invite_member(...)</code></summary>

`POST /v1/InviteMember`

Invite a member

#### 🔌 Usage

```python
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
```

</details>

<details><summary><code>client.workspaces.issue_api_key(...)</code></summary>

`POST /v1/IssueApiKey`

Create an API key

#### 🔌 Usage

```python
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
```

</details>

<details><summary><code>client.workspaces.remove_member(...)</code></summary>

`POST /v1/RemoveMember`

Remove a member

#### 🔌 Usage

```python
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
```

</details>

<details><summary><code>client.workspaces.rename(...)</code></summary>

`POST /v1/RenameWorkspace`

Update a workspace

#### 🔌 Usage

```python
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
```

</details>

<details><summary><code>client.workspaces.revoke_api_key(...)</code></summary>

`POST /v1/RevokeApiKey`

Revoke an API key

#### 🔌 Usage

```python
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
```

</details>

<details><summary><code>client.workspaces.revoke_invitation(...)</code></summary>

`POST /v1/RevokeInvitation`

Revoke an invitation

#### 🔌 Usage

```python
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
```

</details>

<details><summary><code>client.workspaces.get_keys(...)</code></summary>

`GET /v1/WorkspaceKeys/{key}`

List API keys

#### 🔌 Usage

```python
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
```

**Parameters:**

- `key` (required)
- `stream`
- `version`
- `sig`

</details>

<details><summary><code>client.workspaces.get_members(...)</code></summary>

`GET /v1/WorkspaceMembers/{key}`

List members

#### 🔌 Usage

```python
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
```

**Parameters:**

- `key` (required)
- `stream`
- `version`
- `sig`

</details>

## AdsClient

<details><summary><code>client.ads.propose_change_sheet(...)</code></summary>

`POST /v1/ads/change-sheets`

Create a Change Sheet

#### 🔌 Usage

```python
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
```

</details>

<details><summary><code>client.ads.get_change_sheet(...)</code></summary>

`GET /v1/ads/change-sheets/{changeSheetId}`

Get a Change Sheet

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.ads.get_change_sheet(
    change_sheet_id="changeSheetId",
)
```

**Parameters:**

- `change_sheet_id` (required)

</details>

<details><summary><code>client.ads.approve_change(...)</code></summary>

`POST /v1/ApproveAdChange`

Approve an ad change

#### 🔌 Usage

```python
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
```

</details>

<details><summary><code>client.ads.configure_writes(...)</code></summary>

`POST /v1/ConfigureAdAccountWrites`

Set ad account limits

#### 🔌 Usage

```python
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
```

</details>

<details><summary><code>client.ads.connect_account(...)</code></summary>

`POST /v1/ConnectAdAccount`

Connect an ad account

#### 🔌 Usage

```python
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
```

</details>

<details><summary><code>client.ads.disconnect_account(...)</code></summary>

`POST /v1/DisconnectAdAccount`

Disconnect an ad account

#### 🔌 Usage

```python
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
```

</details>

<details><summary><code>client.ads.propose_change(...)</code></summary>

`POST /v1/ProposeAdChange`

Propose an ad change

#### 🔌 Usage

```python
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
```

</details>

<details><summary><code>client.ads.reject_change(...)</code></summary>

`POST /v1/RejectAdChange`

Reject an ad change

#### 🔌 Usage

```python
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
```

</details>

<details><summary><code>client.ads.rollback_change(...)</code></summary>

`POST /v1/RollbackAdChange`

Undo an ad change

#### 🔌 Usage

```python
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
```

</details>

<details><summary><code>client.ads.get(...)</code></summary>

`GET /v1/WorkspaceAds/{key}`

List ad accounts and changes

#### 🔌 Usage

```python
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
```

**Parameters:**

- `key` (required)
- `stream`
- `version`
- `sig`

</details>

<details><summary><code>client.ads.watch(...)</code></summary>

`GET /v1/WorkspaceAds/{key}/watch`

Stream ad updates

#### 🔌 Usage

```python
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
```

**Parameters:**

- `key` (required)

</details>

## AnalyticsClient

<details><summary><code>client.analytics.list_account_metrics(...)</code></summary>

`GET /v1/analytics/accounts`

List account metrics

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.analytics.list_account_metrics(
    connection_id="connectionId",
    cursor="cursor",
    limit="limit",
    platform="platform",
    profile_id="profileId",
)
```

**Parameters:**

- `connection_id`
- `cursor`
- `limit`
- `platform`
- `profile_id`

</details>

<details><summary><code>client.analytics.list_paid_ad_metrics(...)</code></summary>

`GET /v1/analytics/ads`

List ad metrics

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.analytics.list_paid_ad_metrics(
    ad_account_id="adAccountId",
    cursor="cursor",
    limit="limit",
    network="network",
    profile_id="profileId",
)
```

**Parameters:**

- `ad_account_id`
- `cursor`
- `limit`
- `network`
- `profile_id`

</details>

<details><summary><code>client.analytics.get_delta(...)</code></summary>

`GET /v1/analytics/delta`

Get what changed

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.analytics.get_delta(
    ad_account_id="adAccountId",
    connection_id="connectionId",
    limit="limit",
    profile_id="profileId",
    since="since",
)
```

**Parameters:**

- `ad_account_id`
- `connection_id`
- `limit`
- `profile_id`
- `since`

</details>

<details><summary><code>client.analytics.list_post_metrics(...)</code></summary>

`GET /v1/analytics/posts`

List post metrics

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.analytics.list_post_metrics(
    connection_id="connectionId",
    cursor="cursor",
    limit="limit",
    platform="platform",
    profile_id="profileId",
)
```

**Parameters:**

- `connection_id`
- `cursor`
- `limit`
- `platform`
- `profile_id`

</details>

<details><summary><code>client.analytics.get(...)</code></summary>

`GET /v1/WorkspaceAnalytics/{key}`

Get workspace analytics

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.analytics.get(
    key="key",
    stream="stream",
    version=2,
    sig="sig",
)
```

**Parameters:**

- `key` (required)
- `stream`
- `version`
- `sig`

</details>

## PostsClient

<details><summary><code>client.posts.cancel(...)</code></summary>

`POST /v1/CancelPost`

Cancel a post

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.posts.cancel(
    input={
        "post_id": "postId",
        "workspace_id": "workspaceId"
    },
)
```

</details>

<details><summary><code>client.posts.create(...)</code></summary>

`POST /v1/CreatePost`

Create a post

#### 🔌 Usage

```python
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

</details>

<details><summary><code>client.posts.retry_target(...)</code></summary>

`POST /v1/posts/{postId}/targets/{targetId}/retry`

Retry a failed target

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.posts.retry_target(
    post_id="postId",
    target_id="targetId",
)
```

**Parameters:**

- `post_id` (required)
- `target_id` (required)

</details>

<details><summary><code>client.posts.validate(...)</code></summary>

`POST /v1/posts/validate`

Check a post

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.posts.validate(
    parts=[
        {
            "text": "text"
        }
    ],
    targets=[
        {
            "platform": "linkedin",
            "target_id": "targetId"
        }
    ],
)
```

</details>

<details><summary><code>client.posts.review(...)</code></summary>

`POST /v1/ReviewPost`

Review a post

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.posts.review(
    input={
        "comment": "comment",
        "decision": "approved",
        "post_id": "postId",
        "reviewer_name": "reviewerName",
        "workspace_id": "workspaceId"
    },
)
```

</details>

<details><summary><code>client.posts.schedule(...)</code></summary>

`POST /v1/SchedulePost`

Schedule a post

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.posts.schedule(
    command_id="cmd_schedule_post_q4_launch",
    consistency="strong",
    input={
        "post_id": "post_q4_launch",
        "scheduled_at": "2026-12-18T15:00:00.000Z",
        "time_zone": "America/New_York",
        "workspace_id": "ws_northstar"
    },
)
```

</details>

<details><summary><code>client.posts.submit_for_review(...)</code></summary>

`POST /v1/SubmitPostForReview`

Send a post for review

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.posts.submit_for_review(
    input={
        "post_id": "postId",
        "workspace_id": "workspaceId"
    },
)
```

</details>

<details><summary><code>client.posts.update(...)</code></summary>

`POST /v1/UpdatePost`

Update a post

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.posts.update(
    input={
        "parts": [
            {
                "media_ids": [
                    "mediaIds"
                ],
                "text": "text"
            }
        ],
        "post_id": "postId",
        "targets": [
            {
                "platform": "linkedin",
                "social_account_id": "socialAccountId",
                "target_id": "targetId"
            }
        ],
        "workspace_id": "workspaceId"
    },
)
```

</details>

<details><summary><code>client.posts.get(...)</code></summary>

`GET /v1/WorkspacePosts/{key}`

List posts

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.posts.get(
    key="key",
    stream="stream",
    version=3,
    sig="sig",
)
```

**Parameters:**

- `key` (required)
- `stream`
- `version`
- `sig`

</details>

<details><summary><code>client.posts.watch(...)</code></summary>

`GET /v1/WorkspacePosts/{key}/watch`

Stream post updates

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
response = client.posts.watch(
    key="key",
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `key` (required)

</details>

## BillingClient

<details><summary><code>client.billing.cancel_subscription(...)</code></summary>

`POST /v1/CancelSubscription`

Cancel the subscription

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.billing.cancel_subscription(
    input={
        "cancel_immediately": False,
        "workspace_id": "workspaceId"
    },
)
```

</details>

<details><summary><code>client.billing.configure_x_guardrail(...)</code></summary>

`POST /v1/ConfigureXGuardrail`

Set X spending

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.billing.configure_x_guardrail(
    input={
        "mode": "includedAllowance",
        "monthly_cap_cents": 3561034595740197,
        "workspace_id": "workspaceId"
    },
)
```

</details>

<details><summary><code>client.billing.remove_payment_method(...)</code></summary>

`POST /v1/RemovePaymentMethod`

Remove the saved card

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.billing.remove_payment_method(
    input={
        "workspace_id": "workspaceId"
    },
)
```

</details>

<details><summary><code>client.billing.get_usage(...)</code></summary>

`GET /v1/usage`

Get usage

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.billing.get_usage()
```

</details>

<details><summary><code>client.billing.get_entitlements(...)</code></summary>

`GET /v1/WorkspaceEntitlements/{key}`

Get plan limits

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.billing.get_entitlements(
    key="key",
    stream="stream",
    version=9,
    sig="sig",
)
```

**Parameters:**

- `key` (required)
- `stream`
- `version`
- `sig`

</details>

## CapabilitiesClient

<details><summary><code>client.capabilities.get(...)</code></summary>

`GET /v1/capabilities`

Get capabilities

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.capabilities.get()
```

</details>

## QueuesClient

<details><summary><code>client.queues.configure_slots(...)</code></summary>

`POST /v1/ConfigureQueueSlots`

Set queue slots

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.queues.configure_slots(
    input={
        "slots": [
            {
                "day_of_week": 0,
                "time": {
                    "hour": 7,
                    "minute": 59
                }
            }
        ],
        "time_zone": "timeZone",
        "workspace_id": "workspaceId"
    },
)
```

</details>

<details><summary><code>client.queues.get_slots(...)</code></summary>

`GET /v1/WorkspaceQueueSlots/{key}`

Get recurring queue slots

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.queues.get_slots(
    key="key",
    stream="stream",
    version=0,
    sig="sig",
)
```

**Parameters:**

- `key` (required)
- `stream`
- `version`
- `sig`

</details>

## ConnectSessionsClient

<details><summary><code>client.connect_sessions.create(...)</code></summary>

`POST /v1/connect-sessions`

Create a connect session

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.connect_sessions.create(
    platform="linkedin",
    profile_id="profileId",
    redirect_url="redirectUrl",
)
```

</details>

<details><summary><code>client.connect_sessions.get(...)</code></summary>

`GET /v1/connect-sessions/{sessionId}`

Get a connect session

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.connect_sessions.get(
    session_id="sessionId",
)
```

**Parameters:**

- `session_id` (required)

</details>

<details><summary><code>client.connect_sessions.finalize(...)</code></summary>

`POST /v1/connect-sessions/{sessionId}/finalize`

Finish a connect session

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.connect_sessions.finalize(
    session_id="sessionId",
    selected_account_ids=[
        "selectedAccountIds"
    ],
)
```

**Parameters:**

- `session_id` (required)

</details>

## ConnectionsClient

<details><summary><code>client.connections.connect_bluesky_app_password(...)</code></summary>

`POST /v1/connections/bluesky/app-password`

Connect Bluesky with an app password

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.connections.connect_bluesky_app_password(
    app_password="appPassword",
    identifier="identifier",
)
```

</details>

<details><summary><code>client.connections.connect(...)</code></summary>

`POST /v1/ConnectSocialAccount`

Connect a social account

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.connections.connect(
    input={
        "display_name": "displayName",
        "external_account_id": "externalAccountId",
        "handle": "handle",
        "login_kind": "instagramLogin",
        "platform": "linkedin",
        "social_account_id": "socialAccountId",
        "token_expires_at": "tokenExpiresAt",
        "vault_ref": "vaultRef",
        "workspace_id": "workspaceId"
    },
)
```

</details>

<details><summary><code>client.connections.create_connect_link(...)</code></summary>

`POST /v1/CreateConnectLink`

Create a client connect link

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.connections.create_connect_link(
    command_id="cmd_connect_link_01",
    input={
        "allowed_ad_networks": [
            "meta"
        ],
        "allowed_platforms": [
            "linkedin",
            "instagram",
            "tiktok"
        ],
        "connect_link_id": "lnk_northstar_q4",
        "expires_at": "2026-12-30T23:59:59.000Z",
        "label": "Northstar Q4 Client Onboarding",
        "max_uses": 5,
        "token_digest": "sha256_demo_digest_northstar_q4",
        "workspace_id": "ws_northstar"
    },
)
```

</details>

<details><summary><code>client.connections.disconnect(...)</code></summary>

`POST /v1/DisconnectSocialAccount`

Disconnect a social account

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.connections.disconnect(
    input={
        "social_account_id": "socialAccountId",
        "workspace_id": "workspaceId"
    },
)
```

</details>

<details><summary><code>client.connections.revoke_connect_link(...)</code></summary>

`POST /v1/RevokeConnectLink`

Revoke a client connect link

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.connections.revoke_connect_link(
    input={
        "connect_link_id": "connectLinkId",
        "workspace_id": "workspaceId"
    },
)
```

</details>

<details><summary><code>client.connections.set_x_analytics_opt_in(...)</code></summary>

`POST /v1/SetXAnalyticsOptIn`

Turn X analytics on or off

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.connections.set_x_analytics_opt_in(
    input={
        "enabled": False,
        "social_account_id": "socialAccountId",
        "workspace_id": "workspaceId"
    },
)
```

</details>

<details><summary><code>client.connections.get(...)</code></summary>

`GET /v1/WorkspaceConnections/{key}`

List connections

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.connections.get(
    key="key",
    stream="stream",
    version=8,
    sig="sig",
)
```

**Parameters:**

- `key` (required)
- `stream`
- `version`
- `sig`

</details>

<details><summary><code>client.connections.watch(...)</code></summary>

`GET /v1/WorkspaceConnections/{key}/watch`

Stream connection updates

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
response = client.connections.watch(
    key="key",
)
for chunk in response:
    print(chunk)
```

**Parameters:**

- `key` (required)

</details>

## ReviewsClient

<details><summary><code>client.reviews.create_batch(...)</code></summary>

`POST /v1/CreateReviewBatch`

Create a review batch

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.reviews.create_batch(
    command_id="cmd_review_batch_wk51",
    input={
        "expires_at": "2026-12-22T23:59:59.000Z",
        "post_ids": [
            "post_q4_launch"
        ],
        "review_batch_id": "rev_wk51_northstar",
        "title": "Week of Dec 15–21",
        "token_digest": "sha256_demo_review_wk51",
        "workspace_id": "ws_northstar"
    },
)
```

</details>

<details><summary><code>client.reviews.record_decision(...)</code></summary>

`POST /v1/RecordReviewDecision`

Record a review decision

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.reviews.record_decision(
    input={
        "comment": "comment",
        "decision": "approved",
        "post_id": "postId",
        "review_batch_id": "reviewBatchId",
        "reviewer_name": "reviewerName",
        "token_digest": "tokenDigest"
    },
)
```

</details>

<details><summary><code>client.reviews.revoke_batch(...)</code></summary>

`POST /v1/RevokeReviewBatch`

Revoke a review batch

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.reviews.revoke_batch(
    input={
        "review_batch_id": "reviewBatchId",
        "workspace_id": "workspaceId"
    },
)
```

</details>

<details><summary><code>client.reviews.get(...)</code></summary>

`GET /v1/WorkspaceReviews/{key}`

List review batches

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.reviews.get(
    key="key",
    stream="stream",
    version=5,
    sig="sig",
)
```

**Parameters:**

- `key` (required)
- `stream`
- `version`
- `sig`

</details>

## MediaClient

<details><summary><code>client.media.delete(...)</code></summary>

`POST /v1/DeleteMediaAsset`

Delete media

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.media.delete(
    input={
        "media_id": "mediaId",
        "workspace_id": "workspaceId"
    },
)
```

</details>

<details><summary><code>client.media.mark_ready(...)</code></summary>

`POST /v1/MarkMediaReady`

Confirm an upload

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.media.mark_ready(
    input={
        "byte_size": 904634348064233,
        "duration_ms": 6808777930434573,
        "height": 1848099974356733,
        "media_id": "mediaId",
        "sha256": "sha256",
        "width": 4783710718658179,
        "workspace_id": "workspaceId"
    },
)
```

</details>

<details><summary><code>client.media.from_url(...)</code></summary>

`POST /v1/media/from-url`

Add media from a URL

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.media.from_url(
    file_name="fileName",
    source_url="sourceUrl",
)
```

</details>

<details><summary><code>client.media.initiate_upload(...)</code></summary>

`POST /v1/media/uploads`

Start an upload

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.media.initiate_upload(
    byte_size=5979914778377748,
    file_name="fileName",
    mime_type="image/gif",
)
```

</details>

<details><summary><code>client.media.abort_upload(...)</code></summary>

`DELETE /v1/media/uploads/{mediaId}`

Cancel an upload

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.media.abort_upload(
    media_id="mediaId",
)
```

**Parameters:**

- `media_id` (required)

</details>

<details><summary><code>client.media.complete_upload(...)</code></summary>

`POST /v1/media/uploads/{mediaId}/complete`

Finish an upload

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.media.complete_upload(
    media_id="mediaId",
)
```

**Parameters:**

- `media_id` (required)

</details>

<details><summary><code>client.media.resign_upload_parts(...)</code></summary>

`POST /v1/media/uploads/{mediaId}/parts/resign`

Renew upload addresses

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.media.resign_upload_parts(
    media_id="mediaId",
    part_numbers=[
        6040074939669672
    ],
)
```

**Parameters:**

- `media_id` (required)

</details>

<details><summary><code>client.media.reserve_upload(...)</code></summary>

`POST /v1/ReserveMediaUpload`

Reserve a media file

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.media.reserve_upload(
    command_id="cmd_reserve_media_01",
    input={
        "byte_size": 28400000,
        "content_type": "video/mp4",
        "file_name": "warehouse-reel-v3-original.mp4",
        "media_id": "med_reel_q4",
        "storage_key": "ws_northstar/med_reel_q4/warehouse-reel-v3-original.mp4",
        "workspace_id": "ws_northstar"
    },
)
```

</details>

## ProfilesClient

<details><summary><code>client.profiles.list(...)</code></summary>

`GET /v1/profiles`

List profiles

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.profiles.list(
    cursor="cursor",
    external_id="externalId",
    limit="limit",
)
```

**Parameters:**

- `cursor`
- `external_id`
- `limit`

</details>

<details><summary><code>client.profiles.create(...)</code></summary>

`POST /v1/profiles`

Create a profile

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.profiles.create(
    display_name="displayName",
    external_id="externalId",
)
```

</details>

<details><summary><code>client.profiles.get(...)</code></summary>

`GET /v1/profiles/{profileId}`

Get a profile

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.profiles.get(
    profile_id="profileId",
)
```

**Parameters:**

- `profile_id` (required)

</details>

<details><summary><code>client.profiles.upsert_by_external_id(...)</code></summary>

`PUT /v1/profiles/by-external/{externalId}`

Create or update a profile

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.profiles.upsert_by_external_id(
    external_id="externalId",
    display_name="displayName",
)
```

**Parameters:**

- `external_id` (required)

</details>

## WebhooksClient

<details><summary><code>client.webhooks.register(...)</code></summary>

`POST /v1/RegisterWebhookEndpoint`

Add a webhook

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.webhooks.register(
    command_id="cmd_register_hook_01",
    input={
        "endpoint_id": "wh_northstar_ops",
        "events": [
            "post.published",
            "post.failed",
            "social_account.reconnect_required",
            "ad_change.proposed",
            "ad_change.updated"
        ],
        "secret": "whsec_northstar_demo_signing_key",
        "url": "https://hooks.northstar.example/peal",
        "workspace_id": "ws_northstar"
    },
)
```

</details>

<details><summary><code>client.webhooks.revoke(...)</code></summary>

`POST /v1/RevokeWebhookEndpoint`

Remove a webhook

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.webhooks.revoke(
    input={
        "endpoint_id": "endpointId",
        "workspace_id": "workspaceId"
    },
)
```

</details>

<details><summary><code>client.webhooks.replay_delivery(...)</code></summary>

`POST /v1/webhooks/endpoints/{endpointId}/deliveries/{deliveryId}/replay`

Replay a failed delivery

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.webhooks.replay_delivery(
    delivery_id="deliveryId",
    endpoint_id="endpointId",
)
```

**Parameters:**

- `delivery_id` (required)
- `endpoint_id` (required)

</details>

<details><summary><code>client.webhooks.send_test(...)</code></summary>

`POST /v1/webhooks/endpoints/{endpointId}/test`

Send a test event

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.webhooks.send_test(
    endpoint_id="endpointId",
)
```

**Parameters:**

- `endpoint_id` (required)

</details>

<details><summary><code>client.webhooks.list(...)</code></summary>

`GET /v1/WorkspaceWebhooks/{key}`

List webhook endpoints

#### 🔌 Usage

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="YOUR_TOKEN",
    environment=PealEnvironment.PRODUCTION,
)
client.webhooks.list(
    key="key",
    stream="stream",
    version=7,
    sig="sig",
)
```

**Parameters:**

- `key` (required)
- `stream`
- `version`
- `sig`

</details>
