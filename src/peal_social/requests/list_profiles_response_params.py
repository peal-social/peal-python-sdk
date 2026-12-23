from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .profile_params import ProfileParams
    from .pagination_meta_params import PaginationMetaParams

ListProfilesResponseParams = TypedDict(
    "ListProfilesResponseParams",
    {
        "data": "List[ProfileParams]",
        "pagination": "PaginationMetaParams",
    },
)
