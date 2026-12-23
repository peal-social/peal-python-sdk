from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .profile import Profile


class CreateProfilesResponse(BaseModel):
    """CreateProfilesResponse

    :param data: Multi-tenant customer profile grouping connected social & ad accounts.
    :type data: Profile
    """

    data: Profile = Field(
        description="Multi-tenant customer profile grouping connected social & ad accounts."
    )
