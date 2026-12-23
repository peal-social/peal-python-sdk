from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import AdChangeKind
from ..types import AdNetwork


ProposeAdChangeInputParams = TypedDict(
    "ProposeAdChangeInputParams",
    {
        "adAccountId": "str",
        "campaignId": "str",
        "currentValue": "str",
        "estimatedDailySpendDeltaCents": "int",
        "field": "str",
        "kind": "AdChangeKind",
        "linkedPostId": "str",
        "network": "AdNetwork",
        "proposalId": "str",
        "proposedDailyBudgetCents": "int",
        "proposedValue": "str",
        "rationale": "str",
        "targetRef": "str",
        "workspaceId": "str",
    },
)
