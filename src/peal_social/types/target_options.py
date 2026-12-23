from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .linked_in_options import LinkedInOptions
from .x_options import XOptions
from .instagram_options import InstagramOptions
from .facebook_options import FacebookOptions
from .tik_tok_options import TikTokOptions
from .you_tube_options import YouTubeOptions
from .threads_options import ThreadsOptions
from .bluesky_options import BlueskyOptions

# Union type for TargetOptions
# Pydantic will attempt to validate against each type in order
TargetOptions = Union[
    LinkedInOptions,
    XOptions,
    InstagramOptions,
    FacebookOptions,
    TikTokOptions,
    YouTubeOptions,
    ThreadsOptions,
    BlueskyOptions,
]
# TypeAdapter for runtime validation of TargetOptions
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TargetOptions_adapter: TypeAdapter[Any] = TypeAdapter(TargetOptions)
