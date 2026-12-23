from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .ad_change_sheet import AdChangeSheet


class ProposeChangeSheetAdsResponse(BaseModel):
    """ProposeChangeSheetAdsResponse

    :param data: Paid ads Change Sheet with structured diff, learning-phase flag, and audit trail.
    :type data: AdChangeSheet
    """

    data: AdChangeSheet = Field(
        description="Paid ads Change Sheet with structured diff, learning-phase flag, and audit trail."
    )
