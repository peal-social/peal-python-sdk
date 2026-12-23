from __future__ import annotations
from enum import Enum
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import cast as _typing_cast
from .utils.base_model import BaseModel
from .organic_post_metric_snapshot import OrganicPostMetricSnapshot
from .pagination_meta import PaginationMeta


class OrganicPostsAnalyticsReadyResponseBackfillPending(Enum):
    """An enumeration representing different categories.

    :cvar FALSE: False
    :vartype FALSE: str
    """

    FALSE = False

    @staticmethod
    def list():
        """Lists all enum values.

        :return: A list of all enum values.
        :rtype: list
        """
        return list(
            map(
                lambda x: x.value,
                OrganicPostsAnalyticsReadyResponseBackfillPending._member_map_.values(),
            )
        )


OrganicPostsAnalyticsReadyResponseStrictSeparationInvariant = typing.Union[
    typing.Literal["organic_and_paid_never_blended"], typing.Any
]


class OrganicPostsAnalyticsReadyResponse(BaseModel):
    """Strictly organic post-level analytics snapshots (unavailable metrics are null).

    :param backfill_pending: backfill_pending
    :type backfill_pending: OrganicPostsAnalyticsReadyResponseBackfillPending
    :param data: data
    :type data: List[OrganicPostMetricSnapshot]
    :param pagination: Opaque keyset pagination cursor metadata.
    :type pagination: PaginationMeta
    :param strict_separation_invariant: strict_separation_invariant
    :type strict_separation_invariant: OrganicPostsAnalyticsReadyResponseStrictSeparationInvariant
    """

    backfill_pending: OrganicPostsAnalyticsReadyResponseBackfillPending = Field(
        validation_alias="backfillPending",
        serialization_alias="backfillPending",
        default=_typing_cast(
            "OrganicPostsAnalyticsReadyResponseBackfillPending", False
        ),
    )
    data: List[OrganicPostMetricSnapshot]
    pagination: PaginationMeta = Field(
        description="Opaque keyset pagination cursor metadata."
    )
    strict_separation_invariant: OrganicPostsAnalyticsReadyResponseStrictSeparationInvariant = Field(
        validation_alias="strictSeparationInvariant",
        serialization_alias="strictSeparationInvariant",
        default="organic_and_paid_never_blended",
    )
