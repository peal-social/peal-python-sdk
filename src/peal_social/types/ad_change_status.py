from __future__ import annotations
import typing
from typing import Any

AdChangeStatus = typing.Union[
    typing.Literal[
        "pendingApproval",
        "approved",
        "executing",
        "verified",
        "failed",
        "rejected",
        "rolledBack",
    ],
    typing.Any,
]
