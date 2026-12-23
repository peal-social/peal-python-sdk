from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .media_type import MediaType


class ReserveMediaUploadInput(BaseModel):
    """ReserveMediaUploadInput

    :param byte_size: byte_size
    :type byte_size: int
    :param content_type: Supported media MIME types across Peal's 8 social platforms.
    :type content_type: MediaType
    :param file_name: file_name
    :type file_name: str
    :param media_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type media_id: str
    :param storage_key: storage_key
    :type storage_key: str
    :param upload_id: upload_id, defaults to None
    :type upload_id: str, optional
    :param workspace_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type workspace_id: str
    """

    byte_size: int = Field(validation_alias="byteSize", serialization_alias="byteSize")
    content_type: MediaType = Field(
        validation_alias="contentType",
        serialization_alias="contentType",
        description="Supported media MIME types across Peal's 8 social platforms.",
    )
    file_name: str = Field(validation_alias="fileName", serialization_alias="fileName")
    media_id: str = Field(
        validation_alias="mediaId",
        serialization_alias="mediaId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    storage_key: str = Field(
        validation_alias="storageKey", serialization_alias="storageKey"
    )
    upload_id: Optional[str] = Field(
        validation_alias="uploadId", serialization_alias="uploadId", default=None
    )
    workspace_id: str = Field(
        validation_alias="workspaceId",
        serialization_alias="workspaceId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
