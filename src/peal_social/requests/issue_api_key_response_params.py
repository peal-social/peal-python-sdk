from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .stream_commit_params import StreamCommitParams
    from .issue_api_key_response_reply_params import IssueApiKeyResponseReplyParams

IssueApiKeyResponseParams = TypedDict(
    "IssueApiKeyResponseParams",
    {
        "commits": "List[StreamCommitParams]",
        "reply": "IssueApiKeyResponseReplyParams",
        "sig": "NotRequired[str]",
        "stream": "str",
        "version": "int",
    },
)
