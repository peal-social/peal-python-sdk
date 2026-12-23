from __future__ import annotations
from enum import Enum
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from typing import cast as _typing_cast
from .utils.base_model import BaseModel


class InitiateMediaUploadResponsePartsItem(BaseModel):
    """InitiateMediaUploadResponsePartsItem

    :param part_number: part_number
    :type part_number: int
    :param upload_url: upload_url
    :type upload_url: str
    """

    part_number: int = Field(
        validation_alias="partNumber", serialization_alias="partNumber"
    )
    upload_url: str = Field(
        validation_alias="uploadUrl", serialization_alias="uploadUrl"
    )


InitiateMediaUploadResponseUploadMode = typing.Union[
    typing.Literal["single_put", "s3_multipart"], typing.Any
]


class InitiateMediaUploadResponseZeroRecompression(Enum):
    """An enumeration representing different categories.

    :cvar TRUE: True
    :vartype TRUE: str
    """

    TRUE = True

    @staticmethod
    def list():
        """Lists all enum values.

        :return: A list of all enum values.
        :rtype: list
        """
        return list(
            map(
                lambda x: x.value,
                InitiateMediaUploadResponseZeroRecompression._member_map_.values(),
            )
        )


class InitiateMediaUploadResponse(BaseModel):
    """Presigned single PUT or S3 multipart upload instructions (zero API buffering).

    :param bucket: bucket
    :type bucket: str
    :param expires_in_seconds: expires_in_seconds
    :type expires_in_seconds: int
    :param headers: headers, defaults to None
    :type headers: Dict[str, str], optional
    :param media_id: media_id
    :type media_id: str
    :param object_key: object_key
    :type object_key: str
    :param part_size_bytes: part_size_bytes, defaults to None
    :type part_size_bytes: int, optional
    :param parts: parts, defaults to None
    :type parts: List[InitiateMediaUploadResponsePartsItem], optional
    :param public_url: public_url
    :type public_url: str
    :param upload_id: upload_id, defaults to None
    :type upload_id: str, optional
    :param upload_mode: upload_mode
    :type upload_mode: InitiateMediaUploadResponseUploadMode
    :param upload_url: upload_url, defaults to None
    :type upload_url: str, optional
    :param zero_recompression: zero_recompression
    :type zero_recompression: InitiateMediaUploadResponseZeroRecompression
    """

    bucket: str
    expires_in_seconds: int = Field(
        validation_alias="expiresInSeconds", serialization_alias="expiresInSeconds"
    )
    headers: Optional[Dict[str, str]] = Field(default=None)
    media_id: str = Field(validation_alias="mediaId", serialization_alias="mediaId")
    object_key: str = Field(
        validation_alias="objectKey", serialization_alias="objectKey"
    )
    part_size_bytes: Optional[int] = Field(
        validation_alias="partSizeBytes",
        serialization_alias="partSizeBytes",
        default=None,
    )
    parts: Optional[List[InitiateMediaUploadResponsePartsItem]] = Field(default=None)
    public_url: str = Field(
        validation_alias="publicUrl", serialization_alias="publicUrl"
    )
    upload_id: Optional[str] = Field(
        validation_alias="uploadId", serialization_alias="uploadId", default=None
    )
    upload_mode: InitiateMediaUploadResponseUploadMode = Field(
        validation_alias="uploadMode", serialization_alias="uploadMode"
    )
    upload_url: Optional[str] = Field(
        validation_alias="uploadUrl", serialization_alias="uploadUrl", default=None
    )
    zero_recompression: InitiateMediaUploadResponseZeroRecompression = Field(
        validation_alias="zeroRecompression",
        serialization_alias="zeroRecompression",
        default=_typing_cast("InitiateMediaUploadResponseZeroRecompression", True),
    )
