# Reference
## Workspaces
<details><summary><code>client.workspaces.<a href="src/peal_social/workspaces/client.py#L44-L94">accept_invitation</a>(...) -> CommandReceipt</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds the signed-in person to the workspace that invited them.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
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
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `AcceptInvitationInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workspaces.<a href="src/peal_social/workspaces/client.py#L96-L141">change_member_role</a>(...) -> CommandReceipt</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Makes a member an `owner`, `editor`, or `approver`. A workspace always keeps at least one owner.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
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
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `ChangeMemberRoleInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workspaces.<a href="src/peal_social/workspaces/client.py#L143-L194">create</a>(...) -> CreateWorkspaceResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a workspace owned by the signed-in person.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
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
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `CreateWorkspaceInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workspaces.<a href="src/peal_social/workspaces/client.py#L196-L241">erase</a>(...) -> CommandReceipt</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Permanently deletes the workspace with its posts, media, analytics, and account access. It can't be undone.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.workspaces.erase(
    input={
        "workspace_id": "workspaceId"
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `EraseWorkspaceInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workspaces.<a href="src/peal_social/workspaces/client.py#L243-L293">invite_member</a>(...) -> CommandReceipt</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Emails someone an invitation to join as an `owner`, `editor`, or `approver`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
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
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `InviteMemberInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workspaces.<a href="src/peal_social/workspaces/client.py#L295-L347">issue_api_key</a>(...) -> IssueApiKeyResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates an API key with the scopes you choose.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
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
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `IssueApiKeyInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workspaces.<a href="src/peal_social/workspaces/client.py#L349-L394">remove_member</a>(...) -> CommandReceipt</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes someone from the workspace. The last owner can't be removed.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.workspaces.remove_member(
    input={
        "user_id": "userId",
        "workspace_id": "workspaceId"
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `RemoveMemberInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workspaces.<a href="src/peal_social/workspaces/client.py#L396-L445">rename</a>(...) -> CommandReceipt</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes the workspace's name and timezone.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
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
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `RenameWorkspaceInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workspaces.<a href="src/peal_social/workspaces/client.py#L447-L492">revoke_api_key</a>(...) -> CommandReceipt</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Revokes an API key. It stops working right away.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.workspaces.revoke_api_key(
    input={
        "api_key_id": "apiKeyId",
        "workspace_id": "workspaceId"
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `RevokeApiKeyInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workspaces.<a href="src/peal_social/workspaces/client.py#L494-L539">revoke_invitation</a>(...) -> CommandReceipt</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Cancels an invitation that hasn't been accepted.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.workspaces.revoke_invitation(
    input={
        "invitation_id": "invitationId",
        "workspace_id": "workspaceId"
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `RevokeInvitationInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workspaces.<a href="src/peal_social/workspaces/client.py#L541-L590">get_keys</a>(...) -> typing.Optional[GetKeysWorkspacesResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists API keys with their name, scopes, and status. It never returns the keys themselves.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.workspaces.get_keys(
    key="key",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**key:** `str` — Your workspace's ID, such as `ws_northstar`.
    
</dd>
</dl>

<dl>
<dd>

**stream:** `typing.Optional[str]` — The `stream` from a write's receipt. Send it with `version` to be sure the result includes that write.
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[int]` — The `version` from a write's receipt.
    
</dd>
</dl>

<dl>
<dd>

**sig:** `typing.Optional[str]` — The `sig` from a write's receipt, if it has one.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workspaces.<a href="src/peal_social/workspaces/client.py#L592-L641">get_members</a>(...) -> typing.Optional[GetMembersWorkspacesResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists members with their roles, and invitations that are still open.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.workspaces.get_members(
    key="key",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**key:** `str` — Your workspace's ID, such as `ws_northstar`.
    
</dd>
</dl>

<dl>
<dd>

**stream:** `typing.Optional[str]` — The `stream` from a write's receipt. Send it with `version` to be sure the result includes that write.
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[int]` — The `version` from a write's receipt.
    
</dd>
</dl>

<dl>
<dd>

**sig:** `typing.Optional[str]` — The `sig` from a write's receipt, if it has one.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Ads
<details><summary><code>client.ads.<a href="src/peal_social/ads/client.py#L47-L132">propose_change_sheet</a>(...) -> ProposeChangeSheetAdsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Proposes an ad change that waits for an owner's approval. A budget change of more than 50% is refused by default, and more than 20% adds a warning.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.ads.propose_change_sheet(
    ad_account_id="adAccountId",
    currency="currency",
    current_value="currentValue",
    field="field",
    kind="pauseCampaign",
    network="meta",
    proposed_value="proposedValue",
    rationale="rationale",
    target_ref="targetRef",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ad_account_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**currency:** `Iso4217Currency` 
    
</dd>
</dl>

<dl>
<dd>

**current_value:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**field:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**kind:** `AdChangeKind` 
    
</dd>
</dl>

<dl>
<dd>

**network:** `AdNetwork` 
    
</dd>
</dl>

<dl>
<dd>

**proposed_value:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**rationale:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**target_ref:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**current_daily_budget_minor_units:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**proposed_daily_budget_minor_units:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ads.<a href="src/peal_social/ads/client.py#L134-L165">get_change_sheet</a>(...) -> GetChangeSheetAdsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a proposed ad change and its status.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.ads.get_change_sheet(
    change_sheet_id="changeSheetId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**change_sheet_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ads.<a href="src/peal_social/ads/client.py#L167-L219">approve_change</a>(...) -> CommandReceipt</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Approves a proposed ad change. Peal checks it against the account's limits, applies it, and confirms it on the ad network.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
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
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `ApproveAdChangeInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ads.<a href="src/peal_social/ads/client.py#L221-L272">configure_writes</a>(...) -> CommandReceipt</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Allows or blocks approved changes on an ad account, and sets its daily cap and monthly ceiling.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.ads.configure_writes(
    input={
        "ad_account_id": "adAccountId",
        "daily_budget_cap_cents": 1,
        "enable_writes": True,
        "monthly_spend_ceiling_cents": 1,
        "workspace_id": "workspaceId"
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `ConfigureAdAccountWritesInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ads.<a href="src/peal_social/ads/client.py#L274-L327">connect_account</a>(...) -> ConnectAdAccountResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds an ad account, which starts as read-only. The Peal app calls this for you after sign-in on the ad network.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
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
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `ConnectAdAccountInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ads.<a href="src/peal_social/ads/client.py#L329-L374">disconnect_account</a>(...) -> CommandReceipt</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Disconnects an ad account and deletes its stored access.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.ads.disconnect_account(
    input={
        "ad_account_id": "adAccountId",
        "workspace_id": "workspaceId"
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `DisconnectAdAccountInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ads.<a href="src/peal_social/ads/client.py#L376-L436">propose_change</a>(...) -> ProposeAdChangeResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a Change Sheet that waits for an owner's approval. Nothing changes on the ad network until then.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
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
        "linked_post_id": None,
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
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `ProposeAdChangeInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ads.<a href="src/peal_social/ads/client.py#L438-L487">reject_change</a>(...) -> CommandReceipt</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Rejects a proposed ad change, with a reason.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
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
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `RejectAdChangeInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ads.<a href="src/peal_social/ads/client.py#L489-L536">rollback_change</a>(...) -> CommandReceipt</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Restores the value from before a verified change.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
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
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `RollbackAdChangeInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ads.<a href="src/peal_social/ads/client.py#L538-L585">get</a>(...) -> typing.Optional[GetAdsResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns connected ad accounts, campaigns, and proposed changes.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.ads.get(
    key="key",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**key:** `str` — Your workspace's ID, such as `ws_northstar`.
    
</dd>
</dl>

<dl>
<dd>

**stream:** `typing.Optional[str]` — The `stream` from a write's receipt. Send it with `version` to be sure the result includes that write.
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[int]` — The `version` from a write's receipt.
    
</dd>
</dl>

<dl>
<dd>

**sig:** `typing.Optional[str]` — The `sig` from a write's receipt, if it has one.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.ads.<a href="src/peal_social/ads/client.py#L587-L623">watch</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sends the current ad accounts and proposed changes, then again whenever something changes.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.ads.watch(
    key="key",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**key:** `str` — Your workspace's ID, such as `ws_northstar`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Analytics
<details><summary><code>client.analytics.<a href="src/peal_social/analytics/client.py#L32-L83">list_account_metrics</a>(...) -> OrganicAccountsAnalyticsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns followers and totals for each account. A metric the network doesn't provide is `null`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.analytics.list_account_metrics()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**connection_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**platform:** `typing.Optional[SocialPlatform]` 
    
</dd>
</dl>

<dl>
<dd>

**profile_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.analytics.<a href="src/peal_social/analytics/client.py#L85-L136">list_paid_ad_metrics</a>(...) -> PaidAdsAnalyticsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns daily ad results. Amounts are in the ad account's currency, in its smallest unit.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.analytics.list_paid_ad_metrics()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ad_account_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**network:** `typing.Optional[AdNetwork]` 
    
</dd>
</dl>

<dl>
<dd>

**profile_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.analytics.<a href="src/peal_social/analytics/client.py#L138-L189">get_delta</a>(...) -> GetDeltaAnalyticsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns rows added or updated since a cursor. Leave out `since` to start from the beginning. Without the `ads:read` scope, ad results are left out.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.analytics.get_delta()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ad_account_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**connection_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**profile_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**since:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.analytics.<a href="src/peal_social/analytics/client.py#L191-L242">list_post_metrics</a>(...) -> OrganicPostsAnalyticsReadyResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns results for each post. A metric the network doesn't provide is `null`. While a new account's history loads, the response is `202`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.analytics.list_post_metrics()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**connection_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**platform:** `typing.Optional[SocialPlatform]` 
    
</dd>
</dl>

<dl>
<dd>

**profile_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.analytics.<a href="src/peal_social/analytics/client.py#L244-L291">get</a>(...) -> typing.Optional[GetAnalyticsResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns post results and ad results for the workspace, kept separate.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.analytics.get(
    key="key",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**key:** `str` — Your workspace's ID, such as `ws_northstar`.
    
</dd>
</dl>

<dl>
<dd>

**stream:** `typing.Optional[str]` — The `stream` from a write's receipt. Send it with `version` to be sure the result includes that write.
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[int]` — The `version` from a write's receipt.
    
</dd>
</dl>

<dl>
<dd>

**sig:** `typing.Optional[str]` — The `sig` from a write's receipt, if it has one.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Posts
<details><summary><code>client.posts.<a href="src/peal_social/posts/client.py#L44-L89">cancel</a>(...) -> CommandReceipt</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Cancels a post that hasn't been published. It can't be undone, and it fails once publishing has started.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.posts.cancel(
    input={
        "post_id": "postId",
        "workspace_id": "workspaceId"
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `CancelPostInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.posts.<a href="src/peal_social/posts/client.py#L91-L163">create</a>(...) -> CreatePostResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Saves a new draft for one or more networks. It doesn't check the content, so call the validate endpoint before you schedule.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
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
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `CreatePostInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.posts.<a href="src/peal_social/posts/client.py#L165-L199">retry_target</a>(...) -> RetryTargetPostsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Publishes again to a target that failed. Targets that are already live are left alone.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.posts.retry_target(
    post_id="postId",
    target_id="targetId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**post_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**target_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.posts.<a href="src/peal_social/posts/client.py#L201-L239">validate</a>(...) -> ValidatePostsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Checks text and media against each network's rules without saving anything. `issues` would stop the post from publishing; `warnings` wouldn't.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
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
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**parts:** `typing.List[ValidatePostRequestPartsItem]` 
    
</dd>
</dl>

<dl>
<dd>

**targets:** `typing.List[ValidatePostRequestTargetsItem]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.posts.<a href="src/peal_social/posts/client.py#L241-L291">review</a>(...) -> CommandReceipt</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Approves a post, or sends it back to draft with a comment.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.posts.review(
    input={
        "comment": None,
        "decision": "approved",
        "post_id": "postId",
        "reviewer_name": "reviewerName",
        "workspace_id": "workspaceId"
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `ReviewPostInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.posts.<a href="src/peal_social/posts/client.py#L293-L345">schedule</a>(...) -> CommandReceipt</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sets when a post publishes, in UTC. Use the current time to publish as soon as possible. YouTube posts from an agent or an API key need a person's approval first.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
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
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `SchedulePostInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.posts.<a href="src/peal_social/posts/client.py#L347-L392">submit_for_review</a>(...) -> CommandReceipt</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Asks an owner or approver to review a draft.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.posts.submit_for_review(
    input={
        "post_id": "postId",
        "workspace_id": "workspaceId"
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `SubmitPostForReviewInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.posts.<a href="src/peal_social/posts/client.py#L394-L450">update</a>(...) -> CommandReceipt</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Replaces a post's text, media, and targets. A scheduled or approved post goes back to draft.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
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
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `UpdatePostInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.posts.<a href="src/peal_social/posts/client.py#L452-L499">get</a>(...) -> typing.Optional[GetPostsResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns every post in the workspace with its status and targets.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.posts.get(
    key="key",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**key:** `str` — Your workspace's ID, such as `ws_northstar`.
    
</dd>
</dl>

<dl>
<dd>

**stream:** `typing.Optional[str]` — The `stream` from a write's receipt. Send it with `version` to be sure the result includes that write.
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[int]` — The `version` from a write's receipt.
    
</dd>
</dl>

<dl>
<dd>

**sig:** `typing.Optional[str]` — The `sig` from a write's receipt, if it has one.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.posts.<a href="src/peal_social/posts/client.py#L501-L537">watch</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sends the current posts, then again whenever one changes status.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.posts.watch(
    key="key",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**key:** `str` — Your workspace's ID, such as `ws_northstar`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Billing
<details><summary><code>client.billing.<a href="src/peal_social/billing/client.py#L35-L80">cancel_subscription</a>(...) -> CommandReceipt</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Cancels the workspace's plan. Set `cancelImmediately` to `false` to keep it until the end of the paid period.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.billing.cancel_subscription(
    input={
        "cancel_immediately": True,
        "workspace_id": "workspaceId"
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `CancelSubscriptionInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.billing.<a href="src/peal_social/billing/client.py#L82-L131">configure_x_guardrail</a>(...) -> CommandReceipt</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Chooses whether X posts use the plan's monthly number or your own X app.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.billing.configure_x_guardrail(
    input={
        "mode": "includedAllowance",
        "monthly_cap_cents": 1,
        "workspace_id": "workspaceId"
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `ConfigureXGuardrailInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.billing.<a href="src/peal_social/billing/client.py#L133-L178">remove_payment_method</a>(...) -> CommandReceipt</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes the workspace's saved card. Cancel an active subscription first.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.billing.remove_payment_method(
    input={
        "workspace_id": "workspaceId"
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `RemovePaymentMethodInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.billing.<a href="src/peal_social/billing/client.py#L180-L205">get_usage</a>() -> GetUsageBillingResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the plan, connected accounts, posts published this month, and failed webhook deliveries.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.billing.get_usage()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.billing.<a href="src/peal_social/billing/client.py#L207-L256">get_entitlements</a>(...) -> typing.Optional[GetEntitlementsBillingResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the workspace's plan, its limits, and X usage this month.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.billing.get_entitlements(
    key="key",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**key:** `str` — Your workspace's ID, such as `ws_northstar`.
    
</dd>
</dl>

<dl>
<dd>

**stream:** `typing.Optional[str]` — The `stream` from a write's receipt. Send it with `version` to be sure the result includes that write.
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[int]` — The `version` from a write's receipt.
    
</dd>
</dl>

<dl>
<dd>

**sig:** `typing.Optional[str]` — The `sig` from a write's receipt, if it has one.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Capabilities
<details><summary><code>client.capabilities.<a href="src/peal_social/capabilities/client.py#L26-L51">get</a>() -> CapabilitiesEnvelope</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists the social and ad networks this Peal server has switched on, with the API version it uses for each.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.capabilities.get()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Queues
<details><summary><code>client.queues.<a href="src/peal_social/queues/client.py#L32-L81">configure_slots</a>(...) -> CommandReceipt</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Replaces the workspace's weekly queue slots. Send the full list each time. `dayOfWeek` runs from 0 (Sunday) to 6 (Saturday).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.queues.configure_slots(
    input={
        "slots": [
            {
                "day_of_week": 1,
                "time": {
                    "hour": 1,
                    "minute": 1
                }
            }
        ],
        "time_zone": "timeZone",
        "workspace_id": "workspaceId"
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `ConfigureQueueSlotsInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.queues.<a href="src/peal_social/queues/client.py#L83-L132">get_slots</a>(...) -> typing.Optional[GetSlotsQueuesResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Reads the workspace's weekly publishing slots and the time zone they were saved in. Returns `null` when none were ever configured.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.queues.get_slots(
    key="key",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**key:** `str` — Your workspace's ID, such as `ws_northstar`.
    
</dd>
</dl>

<dl>
<dd>

**stream:** `typing.Optional[str]` — The `stream` from a write's receipt. Send it with `version` to be sure the result includes that write.
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[int]` — The `version` from a write's receipt.
    
</dd>
</dl>

<dl>
<dd>

**sig:** `typing.Optional[str]` — The `sig` from a write's receipt, if it has one.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ConnectSessions
<details><summary><code>client.connect_sessions.<a href="src/peal_social/connect_sessions/client.py#L33-L96">create</a>(...) -> CreateConnectSessionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a link where one of your customers can connect a social account. It covers one platform and works once.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.connect_sessions.create(
    platform="linkedin",
    profile_id="profileId",
    redirect_url="redirectUrl",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**platform:** `SocialPlatform` 
    
</dd>
</dl>

<dl>
<dd>

**profile_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**redirect_url:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**credentials_mode:** `typing.Optional[CreateConnectSessionRequestCredentialsMode]` 
    
</dd>
</dl>

<dl>
<dd>

**headless:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**scopes:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**ttl_seconds:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.connect_sessions.<a href="src/peal_social/connect_sessions/client.py#L98-L129">get</a>(...) -> GetConnectSessionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a connect session's status, so you can tell whether the customer finished.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.connect_sessions.get(
    session_id="sessionId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**session_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.connect_sessions.<a href="src/peal_social/connect_sessions/client.py#L131-L171">finalize</a>(...) -> FinalizeConnectSessionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Completes a session by choosing which connected accounts to keep. The accounts have to be connected first.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.connect_sessions.finalize(
    session_id="sessionId",
    selected_account_ids=[
        "selectedAccountIds"
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**session_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**selected_account_ids:** `typing.List[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Connections
<details><summary><code>client.connections.<a href="src/peal_social/connections/client.py#L42-L92">connect_bluesky_app_password</a>(...) -> ConnectBlueskyAppPasswordConnectionsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Connects a Bluesky account with its handle and an app password. Peal stores the password encrypted.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.connections.connect_bluesky_app_password(
    app_password="appPassword",
    identifier="identifier",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**app_password:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**identifier:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**profile_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**service_url:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.connections.<a href="src/peal_social/connections/client.py#L94-L147">connect</a>(...) -> ConnectSocialAccountResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds a social account. The Peal app calls this for you after sign-in on the network. To connect accounts from your own product, use connect sessions.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.connections.connect(
    input={
        "display_name": "displayName",
        "external_account_id": "externalAccountId",
        "handle": "handle",
        "login_kind": None,
        "platform": "linkedin",
        "social_account_id": "socialAccountId",
        "token_expires_at": None,
        "vault_ref": "vaultRef",
        "workspace_id": "workspaceId"
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `ConnectSocialAccountInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.connections.<a href="src/peal_social/connections/client.py#L149-L204">create_connect_link</a>(...) -> CreateConnectLinkResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a link where a client can connect their accounts to your workspace without a Peal login.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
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
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `CreateConnectLinkInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.connections.<a href="src/peal_social/connections/client.py#L206-L254">disconnect</a>(...) -> CommandReceipt</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Disconnects a social account and deletes its stored access. Posts that are already live stay up.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.connections.disconnect(
    input={
        "social_account_id": "socialAccountId",
        "workspace_id": "workspaceId"
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `DisconnectSocialAccountInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.connections.<a href="src/peal_social/connections/client.py#L256-L304">resume_social_account</a>(...) -> CommandReceipt</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Puts a paused account back to work. Accounts are paused when a workspace has more than its plan covers. If the plan has no room, you get a 403. On Scale, each account past 100 costs $1 a month.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.connections.resume_social_account(
    input={
        "social_account_id": "socialAccountId",
        "workspace_id": "workspaceId"
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `ResumeSocialAccountInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.connections.<a href="src/peal_social/connections/client.py#L306-L351">revoke_connect_link</a>(...) -> CommandReceipt</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Turns off a client connect link. Accounts it already connected stay connected.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.connections.revoke_connect_link(
    input={
        "connect_link_id": "connectLinkId",
        "workspace_id": "workspaceId"
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `RevokeConnectLinkInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.connections.<a href="src/peal_social/connections/client.py#L353-L402">set_x_analytics_opt_in</a>(...) -> CommandReceipt</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Turns stats on or off for one X account. X charges $0.005 for each read, so they're off by default.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.connections.set_x_analytics_opt_in(
    input={
        "enabled": True,
        "social_account_id": "socialAccountId",
        "workspace_id": "workspaceId"
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `SetXAnalyticsOptInInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.connections.<a href="src/peal_social/connections/client.py#L404-L451">get</a>(...) -> typing.Optional[GetConnectionsResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns connected social accounts with their status, and active client connect links.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.connections.get(
    key="key",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**key:** `str` — Your workspace's ID, such as `ws_northstar`.
    
</dd>
</dl>

<dl>
<dd>

**stream:** `typing.Optional[str]` — The `stream` from a write's receipt. Send it with `version` to be sure the result includes that write.
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[int]` — The `version` from a write's receipt.
    
</dd>
</dl>

<dl>
<dd>

**sig:** `typing.Optional[str]` — The `sig` from a write's receipt, if it has one.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.connections.<a href="src/peal_social/connections/client.py#L453-L491">watch</a>(...) -> typing.Iterator[bytes]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sends the current connections, then again whenever one is added, removed, or needs reconnecting.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.connections.watch(
    key="key",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**key:** `str` — Your workspace's ID, such as `ws_northstar`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Reviews
<details><summary><code>client.reviews.<a href="src/peal_social/reviews/client.py#L35-L88">create_batch</a>(...) -> CreateReviewBatchResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Groups posts into a review link that a client can open without an account. You choose the link's secret token and send its SHA-256 hash as `tokenDigest`. The link is `https://app.peal.social/review/` followed by the token.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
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
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `CreateReviewBatchInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.reviews.<a href="src/peal_social/reviews/client.py#L90-L140">record_decision</a>(...) -> CommandReceipt</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Records whether a reviewer approved a post in a batch or asked for changes. The post itself doesn't change.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.reviews.record_decision(
    input={
        "comment": None,
        "decision": "approved",
        "post_id": "postId",
        "review_batch_id": "reviewBatchId",
        "reviewer_name": "reviewerName",
        "token_digest": None
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `RecordReviewDecisionInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.reviews.<a href="src/peal_social/reviews/client.py#L142-L187">revoke_batch</a>(...) -> CommandReceipt</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Turns off a client review link. Decisions already made are kept.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.reviews.revoke_batch(
    input={
        "review_batch_id": "reviewBatchId",
        "workspace_id": "workspaceId"
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `RevokeReviewBatchInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.reviews.<a href="src/peal_social/reviews/client.py#L189-L236">get</a>(...) -> typing.Optional[GetReviewsResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns review batches with how many posts have been decided.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.reviews.get(
    key="key",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**key:** `str` — Your workspace's ID, such as `ws_northstar`.
    
</dd>
</dl>

<dl>
<dd>

**stream:** `typing.Optional[str]` — The `stream` from a write's receipt. Send it with `version` to be sure the result includes that write.
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[int]` — The `version` from a write's receipt.
    
</dd>
</dl>

<dl>
<dd>

**sig:** `typing.Optional[str]` — The `sig` from a write's receipt, if it has one.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Media
<details><summary><code>client.media.<a href="src/peal_social/media/client.py#L41-L86">delete</a>(...) -> CommandReceipt</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a file from the media library.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.media.delete(
    input={
        "media_id": "mediaId",
        "workspace_id": "workspaceId"
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `DeleteMediaAssetInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.media.<a href="src/peal_social/media/client.py#L88-L138">mark_ready</a>(...) -> CommandReceipt</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Marks a reserved file as uploaded and records its size and dimensions. Most integrations should finish uploads with the complete endpoint instead.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.media.mark_ready(
    input={
        "byte_size": 1,
        "duration_ms": None,
        "height": None,
        "media_id": "mediaId",
        "sha256": "sha256",
        "width": None,
        "workspace_id": "workspaceId"
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `MarkMediaReadyInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.media.<a href="src/peal_social/media/client.py#L140-L190">from_url</a>(...) -> FromUrlMediaResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds a file that's already online. The address has to be public, use HTTPS, and stay available until the post is published.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.media.from_url(
    file_name="fileName",
    source_url="sourceUrl",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**file_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**source_url:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**mime_type:** `typing.Optional[MediaType]` 
    
</dd>
</dl>

<dl>
<dd>

**profile_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.media.<a href="src/peal_social/media/client.py#L192-L251">initiate_upload</a>(...) -> InitiateUploadMediaResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns an address to send your file to. Files over 90 MB are split into parts.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.media.initiate_upload(
    byte_size=1,
    file_name="fileName",
    mime_type="image/gif",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**byte_size:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**file_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**mime_type:** `MediaType` 
    
</dd>
</dl>

<dl>
<dd>

**multipart:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**part_size_bytes:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**profile_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.media.<a href="src/peal_social/media/client.py#L253-L284">abort_upload</a>(...) -> AbortUploadMediaResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Stops an unfinished upload and removes the parts you've already sent.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.media.abort_upload(
    media_id="mediaId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**media_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.media.<a href="src/peal_social/media/client.py#L286-L328">complete_upload</a>(...) -> CompleteUploadMediaResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Marks the file as ready to use in posts. For a file sent in parts, include each part's `etag`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.media.complete_upload(
    media_id="mediaId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**media_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**parts:** `typing.Optional[typing.List[CompleteMediaUploadRequestPartsItem]]` 
    
</dd>
</dl>

<dl>
<dd>

**sha256:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.media.<a href="src/peal_social/media/client.py#L330-L370">resign_upload_parts</a>(...) -> ResignUploadPartsMediaResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns new addresses for parts of a large upload whose addresses have expired.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.media.resign_upload_parts(
    media_id="mediaId",
    part_numbers=[
        1
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**media_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**part_numbers:** `typing.List[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.media.<a href="src/peal_social/media/client.py#L372-L425">reserve_upload</a>(...) -> ReserveMediaUploadResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Registers a file before it's uploaded. Most integrations should start uploads with the uploads endpoint instead, which also returns an address to send the file to.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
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
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `ReserveMediaUploadInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Profiles
<details><summary><code>client.profiles.<a href="src/peal_social/profiles/client.py#L32-L72">list</a>(...) -> ListProfilesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists the customer profiles in your workspace. Filter by `externalId` to find one by your own ID.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.profiles.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cursor:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**external_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.profiles.<a href="src/peal_social/profiles/client.py#L74-L124">create</a>(...) -> CreateProfilesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a profile that groups one customer's accounts. To create or update in one call, use the upsert endpoint.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.profiles.create(
    display_name="displayName",
    external_id="externalId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**display_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**external_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[typing.Dict[str, str]]` 
    
</dd>
</dl>

<dl>
<dd>

**time_zone:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.profiles.<a href="src/peal_social/profiles/client.py#L126-L155">get</a>(...) -> GetProfilesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns one customer profile.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.profiles.get(
    profile_id="profileId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**profile_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.profiles.<a href="src/peal_social/profiles/client.py#L157-L207">upsert_by_external_id</a>(...) -> UpsertByExternalIdProfilesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a profile for your own customer ID, or updates it if it already exists. You can call it as often as you like.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.profiles.upsert_by_external_id(
    external_id="externalId",
    display_name="displayName",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**external_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**display_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**metadata:** `typing.Optional[typing.Dict[str, str]]` 
    
</dd>
</dl>

<dl>
<dd>

**time_zone:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Webhooks
<details><summary><code>client.webhooks.<a href="src/peal_social/webhooks/client.py#L36-L94">register</a>(...) -> RegisterWebhookEndpointResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds an HTTPS address that Peal calls when the events you choose happen.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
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
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `RegisterWebhookEndpointInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.webhooks.<a href="src/peal_social/webhooks/client.py#L96-L141">revoke</a>(...) -> CommandReceipt</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Stops sending events to an address.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.webhooks.revoke(
    input={
        "endpoint_id": "endpointId",
        "workspace_id": "workspaceId"
    },
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**input:** `RevokeWebhookEndpointInput` — The fields for this action.
    
</dd>
</dl>

<dl>
<dd>

**command_id:** `typing.Optional[str]` — Makes retries safe. Send the same ID with the same input and Peal applies it once.
    
</dd>
</dl>

<dl>
<dd>

**consistency:** `typing.Optional[ConsistencyMode]` — `strong` waits until lists include this change. `eventual` returns right away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.webhooks.<a href="src/peal_social/webhooks/client.py#L143-L177">replay_delivery</a>(...) -> ReplayDeliveryWebhooksResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sends a failed webhook delivery again.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.webhooks.replay_delivery(
    endpoint_id="endpointId",
    delivery_id="deliveryId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**endpoint_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**delivery_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.webhooks.<a href="src/peal_social/webhooks/client.py#L179-L216">send_test</a>(...) -> SendTestWebhooksResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sends a signed test event to a webhook.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.webhooks.send_test(
    endpoint_id="endpointId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**endpoint_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**event_type:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.webhooks.<a href="src/peal_social/webhooks/client.py#L218-L265">list</a>(...) -> typing.Optional[ListWebhooksResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists active webhook endpoints with their URL, events and creation time. Signing secrets are never returned. Requires an owner; API keys need the `workspace:write` scope.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from peal_social import Peal
from peal_social.environment import PealEnvironment

client = Peal(
    token="<token>",
    environment=PealEnvironment.PRODUCTION,
)

client.webhooks.list(
    key="key",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**key:** `str` — Your workspace's ID, such as `ws_northstar`.
    
</dd>
</dl>

<dl>
<dd>

**stream:** `typing.Optional[str]` — The `stream` from a write's receipt. Send it with `version` to be sure the result includes that write.
    
</dd>
</dl>

<dl>
<dd>

**version:** `typing.Optional[int]` — The `version` from a write's receipt.
    
</dd>
</dl>

<dl>
<dd>

**sig:** `typing.Optional[str]` — The `sig` from a write's receipt, if it has one.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

