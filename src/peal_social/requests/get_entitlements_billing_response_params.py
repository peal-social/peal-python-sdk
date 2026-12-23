from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import PlanTier
from ..types import XBillingMode


GetEntitlementsBillingResponseParams = TypedDict(
    "GetEntitlementsBillingResponseParams",
    {
        "billingEnabled": "bool",
        "byoXAppConfigured": "NotRequired[bool]",
        "cancelAtPeriodEnd": "bool",
        "closed": "bool",
        "hasPaymentMethod": "bool",
        "tier": "PlanTier",
        "usageMonth": "NotRequired[str]",
        "xBillingMode": "XBillingMode",
        "xMonthSpendCents": "int",
        "xMonthlyCapCents": "int",
        "xStandardPostsUsed": "int",
    },
)
