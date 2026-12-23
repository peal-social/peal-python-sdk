from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class ResignUploadPartsMediaResponseDataPartsItem(BaseModel):
    """ResignUploadPartsMediaResponseDataPartsItem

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


class ResignUploadPartsMediaResponseData(BaseModel):
    """ResignUploadPartsMediaResponseData

    :param parts: parts
    :type parts: List[ResignUploadPartsMediaResponseDataPartsItem]
    """

    parts: List[ResignUploadPartsMediaResponseDataPartsItem]


class ResignUploadPartsMediaResponse(BaseModel):
    """ResignUploadPartsMediaResponse

    :param data: data
    :type data: ResignUploadPartsMediaResponseData
    """

    data: ResignUploadPartsMediaResponseData
