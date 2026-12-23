from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .media_type import MediaType


class IngestMediaFromUrlRequest(BaseModel):
    """Request payload to register/ingest media from an SSRF-checked public HTTPS URL.

    :param file_name: file_name
    :type file_name: str
    :param mime_type: Supported media MIME types across Peal's 8 social platforms., defaults to None
    :type mime_type: MediaType, optional
    :param profile_id: profile_id, defaults to None
    :type profile_id: str, optional
    :param source_url: source_url
    :type source_url: str
    """

    file_name: str = Field(validation_alias="fileName", serialization_alias="fileName")
    mime_type: Optional[MediaType] = Field(
        validation_alias="mimeType",
        serialization_alias="mimeType",
        default=None,
        description="Supported media MIME types across Peal's 8 social platforms.",
    )
    profile_id: Optional[str] = Field(
        validation_alias="profileId", serialization_alias="profileId", default=None
    )
    source_url: str = Field(
        validation_alias="sourceUrl", serialization_alias="sourceUrl"
    )
