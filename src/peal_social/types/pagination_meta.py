from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class PaginationMeta(BaseModel):
    """Opaque keyset pagination cursor metadata.

    :param has_more: has_more
    :type has_more: bool
    :param next_cursor: next_cursor
    :type next_cursor: str
    """

    has_more: bool = Field(validation_alias="hasMore", serialization_alias="hasMore")
    next_cursor: Optional[str] = Field(
        validation_alias="nextCursor", serialization_alias="nextCursor"
    )
