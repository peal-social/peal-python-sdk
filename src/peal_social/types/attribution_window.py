from __future__ import annotations
import typing
from typing import Any

AttributionWindow = typing.Union[
    typing.Literal[
        "1d_view_7d_click",
        "1d_engaged_view_7d_click",
        "7d_click",
        "1d_click",
        "28d_click",
        "30d_click",
        "data_driven",
        "custom",
    ],
    typing.Any,
]
