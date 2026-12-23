from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class StreamCommit(BaseModel):
    """Individual event stream commit entry inside a CommandReceipt.

    :param sig: sig, defaults to None
    :type sig: str, optional
    :param stream: stream
    :type stream: str
    :param version: version
    :type version: int
    """

    sig: Optional[str] = Field(default=None)
    stream: str
    version: int
