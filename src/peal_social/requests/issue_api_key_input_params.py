from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import ApiScope


IssueApiKeyInputParams = TypedDict(
    "IssueApiKeyInputParams",
    {
        "apiKeyId": "str",
        "digest": "str",
        "label": "str",
        "prefix": "str",
        "scopes": "List[ApiScope]",
        "workspaceId": "str",
    },
)
