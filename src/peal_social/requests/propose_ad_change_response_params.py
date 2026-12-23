from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .stream_commit_params import StreamCommitParams
    from .propose_ad_change_response_reply_params import (
        ProposeAdChangeResponseReplyParams,
    )

ProposeAdChangeResponseParams = TypedDict(
    "ProposeAdChangeResponseParams",
    {
        "commits": "List[StreamCommitParams]",
        "reply": "ProposeAdChangeResponseReplyParams",
        "sig": "NotRequired[str]",
        "stream": "str",
        "version": "int",
    },
)
