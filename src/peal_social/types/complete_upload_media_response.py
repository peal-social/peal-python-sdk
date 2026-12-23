from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .media_upload_status import MediaUploadStatus


class CompleteUploadMediaResponse(BaseModel):
    """CompleteUploadMediaResponse

    :param data: Finalized or aborted media upload state.
    :type data: MediaUploadStatus
    """

    data: MediaUploadStatus = Field(
        description="Finalized or aborted media upload state."
    )
