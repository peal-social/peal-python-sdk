from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict


ProfileParams = TypedDict(
    "ProfileParams",
    {
        "createdAt": "str",
        "displayName": "str",
        "externalId": "str",
        "id": "str",
        "metadata": "dict",
        "organizationId": "str",
        "timeZone": "str",
        "updatedAt": "str",
    },
)
