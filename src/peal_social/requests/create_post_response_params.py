from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .stream_commit_params import StreamCommitParams
    from .create_post_response_reply_params import CreatePostResponseReplyParams

CreatePostResponseParams = TypedDict(
    "CreatePostResponseParams",
    {
        "commits": "List[StreamCommitParams]",
        "reply": "CreatePostResponseReplyParams",
        "sig": "NotRequired[str]",
        "stream": "str",
        "version": "int",
    },
)
