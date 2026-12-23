from __future__ import annotations
import typing
from typing import Any

PlatformCapabilityState = typing.Union[
    typing.Literal["ga_cloud", "beta_testers", "byo_only", "disabled"], typing.Any
]
