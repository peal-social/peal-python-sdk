from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from .post_not_found_encoded_params import PostNotFoundEncodedParams
from .post_cannot_schedule_encoded_params import PostCannotScheduleEncodedParams
from .consistency_timeout_encoded_params import ConsistencyTimeoutEncodedParams
from .command_id_reused_encoded_params import CommandIdReusedEncodedParams


ScheduleUnprocessableEntityResponseParams = Union[
    PostNotFoundEncodedParams,
    PostCannotScheduleEncodedParams,
    ConsistencyTimeoutEncodedParams,
    CommandIdReusedEncodedParams,
]
