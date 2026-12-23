from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import AttributionWindow
from ..types import AdNetwork


AdPerformanceRowParams = TypedDict(
    "AdPerformanceRowParams",
    {
        "adAccountId": "str",
        "attributionWindow": "AttributionWindow",
        "campaignId": "str",
        "clicks": "int",
        "conversionAction": "str",
        "conversions": "float",
        "currency": "str",
        "impressions": "int",
        "linkedPostId": "str",
        "network": "AdNetwork",
        "spendCents": "int",
    },
)
