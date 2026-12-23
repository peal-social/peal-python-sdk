from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .profile import Profile
from .pagination_meta import PaginationMeta


class ListProfilesResponse(BaseModel):
    """ListProfilesResponse

    :param data: data
    :type data: List[Profile]
    :param pagination: Opaque keyset pagination cursor metadata.
    :type pagination: PaginationMeta
    """

    data: List[Profile]
    pagination: PaginationMeta = Field(
        description="Opaque keyset pagination cursor metadata."
    )
