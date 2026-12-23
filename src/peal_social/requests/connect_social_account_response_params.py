from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .stream_commit_params import StreamCommitParams
    from .connect_social_account_response_reply_params import (
        ConnectSocialAccountResponseReplyParams,
    )

ConnectSocialAccountResponseParams = TypedDict(
    "ConnectSocialAccountResponseParams",
    {
        "commits": "List[StreamCommitParams]",
        "reply": "ConnectSocialAccountResponseReplyParams",
        "sig": "NotRequired[str]",
        "stream": "str",
        "version": "int",
    },
)
