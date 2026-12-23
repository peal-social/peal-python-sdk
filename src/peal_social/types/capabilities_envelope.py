from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .capabilities_response import CapabilitiesResponse


class CapabilitiesEnvelope(BaseModel):
    """Envelope wrapping live platform capabilities.

    :param data: Live per-platform capability flags (Cloud PostHog fail-closed; self-host fail-open except gated X Ads).
    :type data: CapabilitiesResponse
    """

    data: CapabilitiesResponse = Field(
        description="Live per-platform capability flags (Cloud PostHog fail-closed; self-host fail-open except gated X Ads)."
    )
