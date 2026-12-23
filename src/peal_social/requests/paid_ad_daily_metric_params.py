from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import AttributionWindow
from ..types import AdNetwork
from ..types import PaidAdDailyMetricScope


PaidAdDailyMetricParams = TypedDict(
    "PaidAdDailyMetricParams",
    {
        "adAccountId": "str",
        "adId": "str",
        "adSetId": "str",
        "attributionWindow": "AttributionWindow",
        "campaignId": "str",
        "clicks": "int",
        "conversionAction": "str",
        "conversionValueMinorUnits": "int",
        "conversions": "float",
        "cpcMinorUnits": "int",
        "cpmMinorUnits": "int",
        "ctr": "float",
        "currency": "str",
        "day": "str",
        "deltaSeq": "NotRequired[int]",
        "impressions": "int",
        "isFinalized": "bool",
        "linkedPostId": "str",
        "nativeBoostPostRef": "str",
        "network": "AdNetwork",
        "organizationId": "str",
        "profileId": "str",
        "reach": "int",
        "roas": "float",
        "scope": "PaidAdDailyMetricScope",
        "spendMinorUnits": "int",
        "syncedAt": "str",
    },
)
