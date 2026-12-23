from __future__ import annotations
import typing
from typing import Any

AdAccountStatus = typing.Union[
    typing.Literal["connectedReadOnly", "writesApproved", "paused", "disconnected"],
    typing.Any,
]
