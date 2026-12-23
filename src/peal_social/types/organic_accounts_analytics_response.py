from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .organic_account_metric_snapshot import OrganicAccountMetricSnapshot
from .pagination_meta import PaginationMeta

OrganicAccountsAnalyticsResponseStrictSeparationInvariant = typing.Union[
    typing.Literal["organic_and_paid_never_blended"], typing.Any
]


class OrganicAccountsAnalyticsResponse(BaseModel):
    """Strictly organic account-level analytics snapshots.

    :param data: data
    :type data: List[OrganicAccountMetricSnapshot]
    :param pagination: Opaque keyset pagination cursor metadata.
    :type pagination: PaginationMeta
    :param strict_separation_invariant: strict_separation_invariant
    :type strict_separation_invariant: OrganicAccountsAnalyticsResponseStrictSeparationInvariant
    """

    data: List[OrganicAccountMetricSnapshot]
    pagination: PaginationMeta = Field(
        description="Opaque keyset pagination cursor metadata."
    )
    strict_separation_invariant: OrganicAccountsAnalyticsResponseStrictSeparationInvariant = Field(
        validation_alias="strictSeparationInvariant",
        serialization_alias="strictSeparationInvariant",
        default="organic_and_paid_never_blended",
    )
