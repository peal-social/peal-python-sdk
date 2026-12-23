from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class CompleteMediaUploadRequestPartsItem(BaseModel):
    """CompleteMediaUploadRequestPartsItem

    :param etag: etag
    :type etag: str
    :param part_number: part_number
    :type part_number: int
    """

    etag: str
    part_number: int = Field(
        validation_alias="partNumber", serialization_alias="partNumber"
    )


class CompleteMediaUploadRequest(BaseModel):
    """Payload completing a single PUT or S3 multipart media upload.

    :param parts: parts, defaults to None
    :type parts: List[CompleteMediaUploadRequestPartsItem], optional
    :param sha256: sha256, defaults to None
    :type sha256: str, optional
    """

    parts: Optional[List[CompleteMediaUploadRequestPartsItem]] = Field(default=None)
    sha256: Optional[str] = Field(default=None)
