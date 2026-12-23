from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

MediaUploadStatusStatus = typing.Union[typing.Literal["ready", "aborted"], typing.Any]


class MediaUploadStatus(BaseModel):
    """Finalized or aborted media upload state.

    :param media_id: media_id
    :type media_id: str
    :param object_key: object_key
    :type object_key: str
    :param public_url: public_url
    :type public_url: str
    :param status: status
    :type status: MediaUploadStatusStatus
    """

    media_id: str = Field(validation_alias="mediaId", serialization_alias="mediaId")
    object_key: str = Field(
        validation_alias="objectKey", serialization_alias="objectKey"
    )
    public_url: str = Field(
        validation_alias="publicUrl", serialization_alias="publicUrl"
    )
    status: MediaUploadStatusStatus
