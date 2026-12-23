from __future__ import annotations
import typing
from typing import Any

SocialPlatform = typing.Union[
    typing.Literal[
        "linkedin",
        "x",
        "instagram",
        "facebook",
        "tiktok",
        "youtube",
        "threads",
        "bluesky",
    ],
    typing.Any,
]
