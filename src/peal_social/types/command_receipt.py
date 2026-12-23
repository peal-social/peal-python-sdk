from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .stream_commit import StreamCommit


class CommandReceipt(BaseModel):
    """What a write returns. Pass `stream` and `version` to a read to be sure it includes this write.

    :param commits: All event streams touched by this command.
    :type commits: List[StreamCommit]
    :param reply: Always `null` for actions that don't return anything.
    :type reply: Any
    :param sig: Optional signed consistency token., defaults to None
    :type sig: str, optional
    :param stream: Primary aggregate stream identifier.
    :type stream: str
    :param version: Committed monotonic stream version.
    :type version: int
    """

    commits: List[StreamCommit] = Field(
        description="All event streams touched by this command."
    )
    reply: Optional[Any] = Field(
        description="Always `null` for actions that don't return anything."
    )
    sig: Optional[str] = Field(
        default=None, description="Optional signed consistency token."
    )
    stream: str = Field(description="Primary aggregate stream identifier.")
    version: int = Field(description="Committed monotonic stream version.")
