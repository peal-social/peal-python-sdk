from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .analytics_delta_page import AnalyticsDeltaPage


class GetDeltaAnalyticsResponse(BaseModel):
    """GetDeltaAnalyticsResponse

    :param data: Cursor-based incremental analytics delta page strictly separating organic snapshots and paid ad metrics.
    :type data: AnalyticsDeltaPage
    """

    data: AnalyticsDeltaPage = Field(
        description="Cursor-based incremental analytics delta page strictly separating organic snapshots and paid ad metrics."
    )
