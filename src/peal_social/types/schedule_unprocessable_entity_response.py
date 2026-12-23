from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .post_not_found_encoded import PostNotFoundEncoded
from .post_cannot_schedule_encoded import PostCannotScheduleEncoded
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of ScheduleUnprocessableEntityResponse
class ScheduleUnprocessableEntityResponse_PostNotFound(PostNotFoundEncoded):
    pass


# fernMode variant type for a shared-component member of ScheduleUnprocessableEntityResponse
class ScheduleUnprocessableEntityResponse_PostCannotSchedule(PostCannotScheduleEncoded):
    pass


# fernMode variant type for a shared-component member of ScheduleUnprocessableEntityResponse
class ScheduleUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of ScheduleUnprocessableEntityResponse
class ScheduleUnprocessableEntityResponse_CommandIdReused(CommandIdReusedEncoded):
    pass


# Union type for ScheduleUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
ScheduleUnprocessableEntityResponse = Union[
    PostNotFoundEncoded,
    PostCannotScheduleEncoded,
    ConsistencyTimeoutEncodedData,
    CommandIdReusedEncoded,
]
# TypeAdapter for runtime validation of ScheduleUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ScheduleUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    ScheduleUnprocessableEntityResponse
)
