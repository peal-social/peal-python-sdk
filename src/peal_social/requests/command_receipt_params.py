from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .stream_commit_params import StreamCommitParams

CommandReceiptParams = TypedDict(
    "CommandReceiptParams",
    {
        "commits": "List[StreamCommitParams]",
        "reply": "Any",
        "sig": "NotRequired[str]",
        "stream": "str",
        "version": "int",
    },
)
