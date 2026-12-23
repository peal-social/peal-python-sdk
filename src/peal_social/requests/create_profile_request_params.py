from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict


CreateProfileRequestParams = TypedDict(
    "CreateProfileRequestParams",
    {
        "displayName": "str",
        "externalId": "str",
        "metadata": "NotRequired[dict]",
        "timeZone": "NotRequired[str]",
    },
)
