from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class WatchConnectionsResponse(BaseModel):
    """WatchConnectionsResponse

    :param id: id, defaults to None
    :type id: str, optional
    :param event: event
    :type event: str
    :param data: data
    :type data: str
    """

    id: Optional[str] = Field(default=None)
    event: str
    data: str
