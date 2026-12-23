from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from .post_not_found_encoded_params import PostNotFoundEncodedParams
from .post_not_editable_encoded_params import PostNotEditableEncodedParams
from .empty_post_parts_encoded_params import EmptyPostPartsEncodedParams
from .empty_post_targets_encoded_params import EmptyPostTargetsEncodedParams
from .consistency_timeout_encoded_params import ConsistencyTimeoutEncodedParams
from .command_id_reused_encoded_params import CommandIdReusedEncodedParams


UpdateUnprocessableEntityResponseParams = Union[
    PostNotFoundEncodedParams,
    PostNotEditableEncodedParams,
    EmptyPostPartsEncodedParams,
    EmptyPostTargetsEncodedParams,
    ConsistencyTimeoutEncodedParams,
    CommandIdReusedEncodedParams,
]
