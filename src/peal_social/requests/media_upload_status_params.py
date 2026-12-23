from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import MediaUploadStatusStatus


MediaUploadStatusParams = TypedDict(
    "MediaUploadStatusParams",
    {
        "mediaId": "str",
        "objectKey": "str",
        "publicUrl": "str",
        "status": "MediaUploadStatusStatus",
    },
)
