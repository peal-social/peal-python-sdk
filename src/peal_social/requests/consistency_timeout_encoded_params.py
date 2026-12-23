from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from ..types import ConsistencyTimeoutEncodedTag


ConsistencyTimeoutEncodedParams = TypedDict(
    "ConsistencyTimeoutEncodedParams",
    {
        "_tag": "ConsistencyTimeoutEncodedTag",
        "view": "str",
        "key": "str",
        "stream": "str",
        "version": "float",
    },
)
