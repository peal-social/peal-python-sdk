from __future__ import annotations
import typing
from typing import Any

CredentialsMode = typing.Union[
    typing.Literal["managed_oauth", "byo_credentials", "app_password"], typing.Any
]
