from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .ad_change_sheet_params import AdChangeSheetParams

ProposeChangeSheetAdsResponseParams = TypedDict(
    "ProposeChangeSheetAdsResponseParams",
    {
        "data": "AdChangeSheetParams",
    },
)
