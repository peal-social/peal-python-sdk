from __future__ import annotations
import typing
from typing import Any

PlanTier = typing.Union[
    typing.Literal["free", "pro", "agency", "scale", "selfHosted"], typing.Any
]
