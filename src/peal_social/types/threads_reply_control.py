from __future__ import annotations
import typing
from typing import Any

ThreadsReplyControl = typing.Union[
    typing.Literal[
        "everyone",
        "accounts_you_follow",
        "mentioned_only",
        "parent_post_author_only",
        "followers_only",
    ],
    typing.Any,
]
