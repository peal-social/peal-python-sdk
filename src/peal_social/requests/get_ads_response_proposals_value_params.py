from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import AdChangeKind
from ..types import AdNetwork
from ..types import AdChangeStatus


GetAdsResponseProposalsValueParams = TypedDict(
    "GetAdsResponseProposalsValueParams",
    {
        "adAccountId": "str",
        "approvedBy": "NotRequired[str]",
        "currentValue": "str",
        "estimatedDailySpendDeltaCents": "NotRequired[int]",
        "field": "str",
        "kind": "AdChangeKind",
        "liveVerifiedValue": "NotRequired[str]",
        "network": "AdNetwork",
        "previousValueSnapshot": "NotRequired[str]",
        "proposedDailyBudgetCents": "NotRequired[int]",
        "proposedValue": "str",
        "rationale": "str",
        "status": "AdChangeStatus",
        "targetRef": "NotRequired[str]",
    },
)
