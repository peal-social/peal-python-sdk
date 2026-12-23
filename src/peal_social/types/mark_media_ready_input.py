from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class MarkMediaReadyInput(BaseModel):
    """MarkMediaReadyInput

    :param byte_size: byte_size
    :type byte_size: int
    :param duration_ms: duration_ms
    :type duration_ms: int
    :param height: height
    :type height: int
    :param media_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type media_id: str
    :param sha256: sha256
    :type sha256: str
    :param width: width
    :type width: int
    :param workspace_id: Opaque identifier using only ASCII letters, digits, underscores, and hyphens
    :type workspace_id: str
    """

    byte_size: int = Field(validation_alias="byteSize", serialization_alias="byteSize")
    duration_ms: Optional[int] = Field(
        validation_alias="durationMs", serialization_alias="durationMs"
    )
    height: Optional[int]
    media_id: str = Field(
        validation_alias="mediaId",
        serialization_alias="mediaId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
    sha256: str
    width: Optional[int]
    workspace_id: str = Field(
        validation_alias="workspaceId",
        serialization_alias="workspaceId",
        description="Opaque identifier using only ASCII letters, digits, underscores, and hyphens",
    )
