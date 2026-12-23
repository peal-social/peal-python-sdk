from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class ResignMediaPartsRequest(BaseModel):
    """Part numbers requiring fresh presigned S3 upload URLs.

    :param part_numbers: part_numbers
    :type part_numbers: List[int]
    """

    part_numbers: List[int] = Field(
        validation_alias="partNumbers", serialization_alias="partNumbers"
    )
