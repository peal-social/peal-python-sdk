from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import AdNetwork
from ..types import AdAccountStatus
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .ad_spend_ceiling_params import AdSpendCeilingParams

GetAdsResponseAccountsValueParams = TypedDict(
    "GetAdsResponseAccountsValueParams",
    {
        "ceiling": "AdSpendCeilingParams",
        "committedDailyBudgetCents": "NotRequired[int]",
        "currency": "NotRequired[str]",
        "currentMonthSpendCents": "int",
        "displayName": "str",
        "network": "AdNetwork",
        "status": "AdAccountStatus",
    },
)
