from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import AdSpendCeilingExceededEncodedTag


AdSpendCeilingExceededEncodedParams = TypedDict(
    "AdSpendCeilingExceededEncodedParams",
    {
        "_tag": "AdSpendCeilingExceededEncodedTag",
        "dailyBudgetCapCents": "int",
        "monthlySpendCeilingCents": "int",
        "proposedDailyBudgetCents": "int",
    },
)
