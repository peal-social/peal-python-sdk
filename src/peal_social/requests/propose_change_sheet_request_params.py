from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import AdChangeKind
from ..types import AdNetwork


ProposeChangeSheetRequestParams = TypedDict(
    "ProposeChangeSheetRequestParams",
    {
        "adAccountId": "str",
        "currency": "str",
        "currentDailyBudgetMinorUnits": "NotRequired[int]",
        "currentValue": "str",
        "field": "str",
        "kind": "AdChangeKind",
        "network": "AdNetwork",
        "proposedDailyBudgetMinorUnits": "NotRequired[int]",
        "proposedValue": "str",
        "rationale": "str",
        "targetRef": "str",
    },
)
