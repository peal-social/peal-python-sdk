from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .consistency_mode import ConsistencyMode
from .disconnect_social_account_input import DisconnectSocialAccountInput


class DisconnectSocialAccountRequest(BaseModel):
    """Disconnect a social account

    :param command_id: Makes retries safe. Send the same ID with the same input and Peal applies it once., defaults to None
    :type command_id: str, optional
    :param consistency: `strong` waits until lists include this change. `eventual` returns right away., defaults to None
    :type consistency: ConsistencyMode, optional
    :param input: input
    :type input: DisconnectSocialAccountInput
    """

    command_id: Optional[str] = Field(
        validation_alias="commandId",
        serialization_alias="commandId",
        default=None,
        description="Makes retries safe. Send the same ID with the same input and Peal applies it once.",
    )
    consistency: Optional[ConsistencyMode] = Field(
        default=None,
        description="`strong` waits until lists include this change. `eventual` returns right away.",
    )
    input: DisconnectSocialAccountInput
