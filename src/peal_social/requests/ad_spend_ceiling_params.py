from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict


AdSpendCeilingParams = TypedDict(
    "AdSpendCeilingParams",
    {
        "currency": "str",
        "dailyBudgetCapCents": "int",
        "learningPhaseWarnDeltaPct": "NotRequired[int]",
        "max24hBudgetDeltaPct": "NotRequired[int]",
        "maxCampaignsCreatedPer24h": "NotRequired[int]",
        "monthlySpendCeilingCents": "int",
    },
)
