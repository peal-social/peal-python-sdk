from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import AdAccountSafetyStatus


AdAccountSafetyParams = TypedDict(
    "AdAccountSafetyParams",
    {
        "adAccountId": "str",
        "currency": "str",
        "dailyBudgetCapMinorUnits": "int",
        "enableWrites": "bool",
        "learningPhaseWarnDeltaPct": "int",
        "max24hBudgetDeltaPct": "int",
        "maxCampaignsCreatedPer24h": "int",
        "monthlySpendCeilingMinorUnits": "int",
        "status": "AdAccountSafetyStatus",
    },
)
