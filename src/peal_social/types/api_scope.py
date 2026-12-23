from __future__ import annotations
import typing
from typing import Any

ApiScope = typing.Union[
    typing.Literal[
        "workspace:read",
        "workspace:write",
        "workspace:publish",
        "ads:read",
        "ads:propose",
    ],
    typing.Any,
]
