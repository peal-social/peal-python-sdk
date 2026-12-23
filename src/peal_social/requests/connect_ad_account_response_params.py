from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .stream_commit_params import StreamCommitParams
    from .connect_ad_account_response_reply_params import (
        ConnectAdAccountResponseReplyParams,
    )

ConnectAdAccountResponseParams = TypedDict(
    "ConnectAdAccountResponseParams",
    {
        "commits": "List[StreamCommitParams]",
        "reply": "ConnectAdAccountResponseReplyParams",
        "sig": "NotRequired[str]",
        "stream": "str",
        "version": "int",
    },
)
