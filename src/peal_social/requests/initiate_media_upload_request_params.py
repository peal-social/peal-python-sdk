from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import MediaType


InitiateMediaUploadRequestParams = TypedDict(
    "InitiateMediaUploadRequestParams",
    {
        "byteSize": "int",
        "fileName": "str",
        "mimeType": "MediaType",
        "multipart": "NotRequired[bool]",
        "partSizeBytes": "NotRequired[int]",
        "profileId": "NotRequired[str]",
    },
)
