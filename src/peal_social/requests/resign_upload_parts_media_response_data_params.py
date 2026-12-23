from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .resign_upload_parts_media_response_data_parts_item_params import (
        ResignUploadPartsMediaResponseDataPartsItemParams,
    )

ResignUploadPartsMediaResponseDataParams = TypedDict(
    "ResignUploadPartsMediaResponseDataParams",
    {
        "parts": "List[ResignUploadPartsMediaResponseDataPartsItemParams]",
    },
)
