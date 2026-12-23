from __future__ import annotations
import typing
from typing import Any

SocialLoginKind = typing.Union[
    typing.Literal[
        "instagramLogin",
        "facebookLogin",
        "unifiedLogin",
        "linkedinProfile",
        "linkedinPage",
    ],
    typing.Any,
]
