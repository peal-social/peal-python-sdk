from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class RejectChangeSheetRequest(BaseModel):
    """Optional reason when rejecting a proposed Change Sheet.

    :param reason: reason, defaults to None
    :type reason: str, optional
    """

    reason: Optional[str] = Field(default=None)
