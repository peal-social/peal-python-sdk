from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict


MarkMediaReadyInputParams = TypedDict(
    "MarkMediaReadyInputParams",
    {
        "byteSize": "int",
        "durationMs": "int",
        "height": "int",
        "mediaId": "str",
        "sha256": "str",
        "width": "int",
        "workspaceId": "str",
    },
)
