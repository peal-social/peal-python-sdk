from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .stream_commit_params import StreamCommitParams
    from .reserve_media_upload_response_reply_params import (
        ReserveMediaUploadResponseReplyParams,
    )

ReserveMediaUploadResponseParams = TypedDict(
    "ReserveMediaUploadResponseParams",
    {
        "commits": "List[StreamCommitParams]",
        "reply": "ReserveMediaUploadResponseReplyParams",
        "sig": "NotRequired[str]",
        "stream": "str",
        "version": "int",
    },
)
