from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict


ListWebhooksResponseEndpointsValueParams = TypedDict(
    "ListWebhooksResponseEndpointsValueParams",
    {
        "createdAt": "str",
        "events": "List[str]",
        "url": "str",
    },
)
