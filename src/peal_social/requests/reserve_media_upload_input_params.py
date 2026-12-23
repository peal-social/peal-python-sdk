from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import MediaType


ReserveMediaUploadInputParams = TypedDict(
    "ReserveMediaUploadInputParams",
    {
        "byteSize": "int",
        "contentType": "MediaType",
        "fileName": "str",
        "mediaId": "str",
        "storageKey": "str",
        "uploadId": "NotRequired[str]",
        "workspaceId": "str",
    },
)
