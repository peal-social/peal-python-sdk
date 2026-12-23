from __future__ import annotations
from typing import Any, Dict, List, Union
from typing_extensions import NotRequired, TypedDict
from .api_key_already_exists_encoded_params import ApiKeyAlreadyExistsEncodedParams
from .empty_key_scopes_encoded_params import EmptyKeyScopesEncodedParams
from .consistency_timeout_encoded_params import ConsistencyTimeoutEncodedParams
from .command_id_reused_encoded_params import CommandIdReusedEncodedParams


IssueApiKeyUnprocessableEntityResponseParams = Union[
    ApiKeyAlreadyExistsEncodedParams,
    EmptyKeyScopesEncodedParams,
    ConsistencyTimeoutEncodedParams,
    CommandIdReusedEncodedParams,
]
