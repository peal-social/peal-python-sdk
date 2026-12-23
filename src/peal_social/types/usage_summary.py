from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class UsageSummary(BaseModel):
    """Workspace plan tier, connected account volume, and webhook DLQ usage summary.

    :param accounts_connected: accounts_connected
    :type accounts_connected: int
    :param dlq_count: dlq_count
    :type dlq_count: int
    :param plan_tier: plan_tier
    :type plan_tier: str
    :param posts_published_this_month: posts_published_this_month
    :type posts_published_this_month: int
    :param profiles_count: profiles_count
    :type profiles_count: int
    :param webhook_endpoints_active: webhook_endpoints_active
    :type webhook_endpoints_active: int
    :param workspace_id: workspace_id
    :type workspace_id: str
    """

    accounts_connected: int = Field(
        validation_alias="accountsConnected", serialization_alias="accountsConnected"
    )
    dlq_count: int = Field(validation_alias="dlqCount", serialization_alias="dlqCount")
    plan_tier: str = Field(validation_alias="planTier", serialization_alias="planTier")
    posts_published_this_month: int = Field(
        validation_alias="postsPublishedThisMonth",
        serialization_alias="postsPublishedThisMonth",
    )
    profiles_count: int = Field(
        validation_alias="profilesCount", serialization_alias="profilesCount"
    )
    webhook_endpoints_active: int = Field(
        validation_alias="webhookEndpointsActive",
        serialization_alias="webhookEndpointsActive",
    )
    workspace_id: str = Field(
        validation_alias="workspaceId", serialization_alias="workspaceId"
    )
