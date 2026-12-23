from __future__ import annotations
import typing
from typing import Any

MediaType = typing.Union[
    typing.Literal[
        "image/gif",
        "image/jpeg",
        "image/png",
        "image/webp",
        "video/mp4",
        "video/quicktime",
        "application/pdf",
    ],
    typing.Any,
]
