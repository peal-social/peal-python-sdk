from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .initiate_media_upload_response_params import InitiateMediaUploadResponseParams

InitiateUploadMediaResponseParams = TypedDict(
    "InitiateUploadMediaResponseParams",
    {
        "data": "InitiateMediaUploadResponseParams",
    },
)
