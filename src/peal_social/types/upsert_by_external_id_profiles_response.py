from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .profile import Profile


class UpsertByExternalIdProfilesResponse(BaseModel):
    """UpsertByExternalIdProfilesResponse

    :param created: created
    :type created: bool
    :param data: Multi-tenant customer profile grouping connected social & ad accounts.
    :type data: Profile
    """

    created: bool
    data: Profile = Field(
        description="Multi-tenant customer profile grouping connected social & ad accounts."
    )
