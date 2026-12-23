from __future__ import annotations
from enum import Enum
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import cast as _typing_cast
from .utils.base_model import BaseModel


class AnalyticsBackfillPendingResponseBackfillPending(Enum):
    """An enumeration representing different categories.

    :cvar TRUE: True
    :vartype TRUE: str
    """

    TRUE = True

    @staticmethod
    def list():
        """Lists all enum values.

        :return: A list of all enum values.
        :rtype: list
        """
        return list(
            map(
                lambda x: x.value,
                AnalyticsBackfillPendingResponseBackfillPending._member_map_.values(),
            )
        )


AnalyticsBackfillPendingResponseStrictSeparationInvariant = typing.Union[
    typing.Literal["organic_and_paid_never_blended"], typing.Any
]


class AnalyticsBackfillPendingResponse(BaseModel):
    """HTTP 202 response indicating initial analytics backfill is in progress.

    :param backfill_job_id: backfill_job_id
    :type backfill_job_id: str
    :param backfill_pending: backfill_pending
    :type backfill_pending: AnalyticsBackfillPendingResponseBackfillPending
    :param estimated_ready_in_seconds: estimated_ready_in_seconds
    :type estimated_ready_in_seconds: int
    :param strict_separation_invariant: strict_separation_invariant
    :type strict_separation_invariant: AnalyticsBackfillPendingResponseStrictSeparationInvariant
    """

    backfill_job_id: str = Field(
        validation_alias="backfillJobId", serialization_alias="backfillJobId"
    )
    backfill_pending: AnalyticsBackfillPendingResponseBackfillPending = Field(
        validation_alias="backfillPending",
        serialization_alias="backfillPending",
        default=_typing_cast("AnalyticsBackfillPendingResponseBackfillPending", True),
    )
    estimated_ready_in_seconds: int = Field(
        validation_alias="estimatedReadyInSeconds",
        serialization_alias="estimatedReadyInSeconds",
    )
    strict_separation_invariant: AnalyticsBackfillPendingResponseStrictSeparationInvariant = Field(
        validation_alias="strictSeparationInvariant",
        serialization_alias="strictSeparationInvariant",
        default="organic_and_paid_never_blended",
    )
