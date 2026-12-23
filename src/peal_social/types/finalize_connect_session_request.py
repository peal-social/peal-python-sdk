from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class FinalizeConnectSessionRequest(BaseModel):
    """Request payload to finalize headless page/account selection.

    :param selected_account_ids: selected_account_ids
    :type selected_account_ids: List[str]
    """

    selected_account_ids: List[str] = Field(
        validation_alias="selectedAccountIds", serialization_alias="selectedAccountIds"
    )
