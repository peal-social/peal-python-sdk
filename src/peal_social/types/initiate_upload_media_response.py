from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .initiate_media_upload_response import InitiateMediaUploadResponse


class InitiateUploadMediaResponse(BaseModel):
    """InitiateUploadMediaResponse

    :param data: Presigned single PUT or S3 multipart upload instructions (zero API buffering).
    :type data: InitiateMediaUploadResponse
    """

    data: InitiateMediaUploadResponse = Field(
        description="Presigned single PUT or S3 multipart upload instructions (zero API buffering)."
    )
