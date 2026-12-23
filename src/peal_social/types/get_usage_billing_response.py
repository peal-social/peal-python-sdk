from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .usage_summary import UsageSummary


class GetUsageBillingResponse(BaseModel):
    """GetUsageBillingResponse

    :param data: Workspace plan tier, connected account volume, and webhook DLQ usage summary.
    :type data: UsageSummary
    """

    data: UsageSummary = Field(
        description="Workspace plan tier, connected account volume, and webhook DLQ usage summary."
    )
