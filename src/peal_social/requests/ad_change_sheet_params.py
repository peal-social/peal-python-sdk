from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import AdChangeKind
from ..types import AdNetwork
from ..types import AdChangeSheetProposedByKind
from ..types import AdChangeStatus


AdChangeSheetParams = TypedDict(
    "AdChangeSheetParams",
    {
        "adAccountId": "str",
        "approvedBy": "str",
        "budgetDeltaPct": "float",
        "createdAt": "str",
        "currency": "str",
        "currentValue": "str",
        "field": "str",
        "id": "str",
        "kind": "AdChangeKind",
        "learningPhaseWarning": "bool",
        "network": "AdNetwork",
        "proposedBy": "str",
        "proposedByKind": "AdChangeSheetProposedByKind",
        "proposedValue": "str",
        "rationale": "str",
        "status": "AdChangeStatus",
        "targetRef": "str",
    },
)
