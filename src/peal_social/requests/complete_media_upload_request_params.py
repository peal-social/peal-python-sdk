from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .complete_media_upload_request_parts_item_params import (
        CompleteMediaUploadRequestPartsItemParams,
    )

CompleteMediaUploadRequestParams = TypedDict(
    "CompleteMediaUploadRequestParams",
    {
        "parts": "NotRequired[List[CompleteMediaUploadRequestPartsItemParams]]",
        "sha256": "NotRequired[str]",
    },
)
