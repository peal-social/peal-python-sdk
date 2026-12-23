from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .media_type import MediaType


class InitiateMediaUploadRequest(BaseModel):
    """Request payload to initiate a direct presigned single PUT or S3 multipart upload.

    :param byte_size: byte_size
    :type byte_size: int
    :param file_name: file_name
    :type file_name: str
    :param mime_type: Supported media MIME types across Peal's 8 social platforms.
    :type mime_type: MediaType
    :param multipart: multipart, defaults to None
    :type multipart: bool, optional
    :param part_size_bytes: part_size_bytes, defaults to None
    :type part_size_bytes: int, optional
    :param profile_id: profile_id, defaults to None
    :type profile_id: str, optional
    """

    byte_size: int = Field(validation_alias="byteSize", serialization_alias="byteSize")
    file_name: str = Field(validation_alias="fileName", serialization_alias="fileName")
    mime_type: MediaType = Field(
        validation_alias="mimeType",
        serialization_alias="mimeType",
        description="Supported media MIME types across Peal's 8 social platforms.",
    )
    multipart: Optional[bool] = Field(default=None)
    part_size_bytes: Optional[int] = Field(
        validation_alias="partSizeBytes",
        serialization_alias="partSizeBytes",
        default=None,
    )
    profile_id: Optional[str] = Field(
        validation_alias="profileId", serialization_alias="profileId", default=None
    )
