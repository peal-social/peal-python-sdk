from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .ad_account_not_found_encoded import AdAccountNotFoundEncoded
from .proposal_not_found_encoded import ProposalNotFoundEncoded
from .proposal_not_pending_encoded import ProposalNotPendingEncoded
from .ad_account_not_approved_for_writes_encoded import (
    AdAccountNotApprovedForWritesEncoded,
)
from .ad_account_currency_unknown_encoded import AdAccountCurrencyUnknownEncoded
from .ad_spend_ceiling_exceeded_encoded import AdSpendCeilingExceededEncoded
from .consistency_timeout_encoded import ConsistencyTimeoutEncodedData
from .command_id_reused_encoded import CommandIdReusedEncoded


# fernMode variant type for a shared-component member of ApproveChangeUnprocessableEntityResponse
class ApproveChangeUnprocessableEntityResponse_AdAccountNotFound(
    AdAccountNotFoundEncoded
):
    pass


# fernMode variant type for a shared-component member of ApproveChangeUnprocessableEntityResponse
class ApproveChangeUnprocessableEntityResponse_ProposalNotFound(
    ProposalNotFoundEncoded
):
    pass


# fernMode variant type for a shared-component member of ApproveChangeUnprocessableEntityResponse
class ApproveChangeUnprocessableEntityResponse_ProposalNotPending(
    ProposalNotPendingEncoded
):
    pass


# fernMode variant type for a shared-component member of ApproveChangeUnprocessableEntityResponse
class ApproveChangeUnprocessableEntityResponse_AdAccountNotApprovedForWrites(
    AdAccountNotApprovedForWritesEncoded
):
    pass


# fernMode variant type for a shared-component member of ApproveChangeUnprocessableEntityResponse
class ApproveChangeUnprocessableEntityResponse_AdAccountCurrencyUnknown(
    AdAccountCurrencyUnknownEncoded
):
    pass


# fernMode variant type for a shared-component member of ApproveChangeUnprocessableEntityResponse
class ApproveChangeUnprocessableEntityResponse_AdSpendCeilingExceeded(
    AdSpendCeilingExceededEncoded
):
    pass


# fernMode variant type for a shared-component member of ApproveChangeUnprocessableEntityResponse
class ApproveChangeUnprocessableEntityResponse_ConsistencyTimeout(
    ConsistencyTimeoutEncodedData
):
    pass


# fernMode variant type for a shared-component member of ApproveChangeUnprocessableEntityResponse
class ApproveChangeUnprocessableEntityResponse_CommandIdReused(CommandIdReusedEncoded):
    pass


# Union type for ApproveChangeUnprocessableEntityResponse
# Pydantic will attempt to validate against each type in order
ApproveChangeUnprocessableEntityResponse = Union[
    AdAccountNotFoundEncoded,
    ProposalNotFoundEncoded,
    ProposalNotPendingEncoded,
    AdAccountNotApprovedForWritesEncoded,
    AdAccountCurrencyUnknownEncoded,
    AdSpendCeilingExceededEncoded,
    ConsistencyTimeoutEncodedData,
    CommandIdReusedEncoded,
]
# TypeAdapter for runtime validation of ApproveChangeUnprocessableEntityResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ApproveChangeUnprocessableEntityResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    ApproveChangeUnprocessableEntityResponse
)
