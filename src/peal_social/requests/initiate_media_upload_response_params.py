from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import InitiateMediaUploadResponseUploadMode
from ..types import InitiateMediaUploadResponseZeroRecompression
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .initiate_media_upload_response_parts_item_params import (
        InitiateMediaUploadResponsePartsItemParams,
    )

InitiateMediaUploadResponseParams = TypedDict(
    "InitiateMediaUploadResponseParams",
    {
        "bucket": "str",
        "expiresInSeconds": "int",
        "headers": "NotRequired[dict]",
        "mediaId": "str",
        "objectKey": "str",
        "partSizeBytes": "NotRequired[int]",
        "parts": "NotRequired[List[InitiateMediaUploadResponsePartsItemParams]]",
        "publicUrl": "str",
        "uploadId": "NotRequired[str]",
        "uploadMode": "InitiateMediaUploadResponseUploadMode",
        "uploadUrl": "NotRequired[str]",
        "zeroRecompression": "InitiateMediaUploadResponseZeroRecompression",
    },
)
