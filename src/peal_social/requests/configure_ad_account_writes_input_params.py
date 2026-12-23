from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict


ConfigureAdAccountWritesInputParams = TypedDict(
    "ConfigureAdAccountWritesInputParams",
    {
        "adAccountId": "str",
        "currency": "NotRequired[str]",
        "dailyBudgetCapCents": "int",
        "enableWrites": "bool",
        "monthlySpendCeilingCents": "int",
        "workspaceId": "str",
    },
)
