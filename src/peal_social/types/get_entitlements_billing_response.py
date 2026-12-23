from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .plan_tier import PlanTier
from .x_billing_mode import XBillingMode


class GetEntitlementsBillingResponse(BaseModel):
    """GetEntitlementsBillingResponse

    :param billing_enabled: billing_enabled
    :type billing_enabled: bool
    :param byo_x_app_configured: byo_x_app_configured, defaults to None
    :type byo_x_app_configured: bool, optional
    :param cancel_at_period_end: cancel_at_period_end
    :type cancel_at_period_end: bool
    :param closed: closed
    :type closed: bool
    :param has_payment_method: has_payment_method
    :type has_payment_method: bool
    :param tier: Peal billing tier: free, pro ($29), agency ($49), scale ($99), or selfHosted ($0).
    :type tier: PlanTier
    :param usage_month: UTC calendar month in YYYY-MM format, defaults to None
    :type usage_month: str, optional
    :param x_billing_mode: How a workspace handles X API publishing costs beyond its included monthly standard-post allowance.
    :type x_billing_mode: XBillingMode
    :param x_month_spend_cents: x_month_spend_cents
    :type x_month_spend_cents: int
    :param x_monthly_cap_cents: x_monthly_cap_cents
    :type x_monthly_cap_cents: int
    :param x_standard_posts_used: x_standard_posts_used
    :type x_standard_posts_used: int
    """

    billing_enabled: bool = Field(
        validation_alias="billingEnabled", serialization_alias="billingEnabled"
    )
    byo_x_app_configured: Optional[bool] = Field(
        validation_alias="byoXAppConfigured",
        serialization_alias="byoXAppConfigured",
        default=None,
    )
    cancel_at_period_end: bool = Field(
        validation_alias="cancelAtPeriodEnd", serialization_alias="cancelAtPeriodEnd"
    )
    closed: bool
    has_payment_method: bool = Field(
        validation_alias="hasPaymentMethod", serialization_alias="hasPaymentMethod"
    )
    tier: PlanTier = Field(
        description="Peal billing tier: free, pro ($29), agency ($49), scale ($99), or selfHosted ($0)."
    )
    usage_month: Optional[str] = Field(
        validation_alias="usageMonth",
        serialization_alias="usageMonth",
        default=None,
        description="UTC calendar month in YYYY-MM format",
    )
    x_billing_mode: XBillingMode = Field(
        validation_alias="xBillingMode",
        serialization_alias="xBillingMode",
        description="How a workspace handles X API publishing costs beyond its included monthly standard-post allowance.",
    )
    x_month_spend_cents: int = Field(
        validation_alias="xMonthSpendCents", serialization_alias="xMonthSpendCents"
    )
    x_monthly_cap_cents: int = Field(
        validation_alias="xMonthlyCapCents", serialization_alias="xMonthlyCapCents"
    )
    x_standard_posts_used: int = Field(
        validation_alias="xStandardPostsUsed", serialization_alias="xStandardPostsUsed"
    )
