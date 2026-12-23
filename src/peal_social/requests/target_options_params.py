from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from .linked_in_options_params import LinkedInOptionsParams
from .x_options_params import XOptionsParams
from .instagram_options_params import InstagramOptionsParams
from .facebook_options_params import FacebookOptionsParams
from .tik_tok_options_params import TikTokOptionsParams
from .you_tube_options_params import YouTubeOptionsParams
from .threads_options_params import ThreadsOptionsParams
from .bluesky_options_params import BlueskyOptionsParams


TargetOptionsParams = Union[
    LinkedInOptionsParams,
    XOptionsParams,
    InstagramOptionsParams,
    FacebookOptionsParams,
    TikTokOptionsParams,
    YouTubeOptionsParams,
    ThreadsOptionsParams,
    BlueskyOptionsParams,
]
