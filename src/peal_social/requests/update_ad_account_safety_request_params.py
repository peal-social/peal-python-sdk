from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict


UpdateAdAccountSafetyRequestParams = TypedDict(
    "UpdateAdAccountSafetyRequestParams",
    {
        "currency": "str",
        "dailyBudgetCapMinorUnits": "int",
        "enableWrites": "bool",
        "learningPhaseWarnDeltaPct": "NotRequired[int]",
        "max24hBudgetDeltaPct": "NotRequired[int]",
        "maxCampaignsCreatedPer24h": "NotRequired[int]",
        "monthlySpendCeilingMinorUnits": "int",
    },
)
