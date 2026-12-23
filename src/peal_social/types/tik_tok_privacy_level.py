from __future__ import annotations
import typing
from typing import Any

TikTokPrivacyLevel = typing.Union[
    typing.Literal[
        "PUBLIC_TO_EVERYONE",
        "MUTUAL_FOLLOW_FRIENDS",
        "FOLLOWER_OF_CREATOR",
        "SELF_ONLY",
    ],
    typing.Any,
]
