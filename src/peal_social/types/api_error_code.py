from __future__ import annotations
import typing
from typing import Any

ApiErrorCode = typing.Union[
    typing.Literal[
        "INVALID_REQUEST",
        "AMBIGUOUS_PROFILE",
        "UNAUTHORIZED",
        "FORBIDDEN_SCOPE",
        "HUMAN_SESSION_REQUIRED",
        "STEP_UP_AUTH_REQUIRED",
        "FEATURE_DISABLED",
        "NOT_FOUND",
        "CONFLICT",
        "IDEMPOTENCY_KEY_CONFLICT",
        "IDEMPOTENCY_KEY_REQUIRED",
        "DRIFT_DETECTED",
        "IDOR_ACCOUNT_MISMATCH",
        "TARGET_ALREADY_PUBLISHED",
        "PREFLIGHT_VALIDATION_FAILED",
        "SPEND_CEILING_EXCEEDED",
        "BUDGET_DELTA_EXCEEDED",
        "RATE_LIMITED",
        "AD_ACCOUNT_WRITE_CAP",
        "MEDIA_TRANSFER_INTERRUPTED",
        "UPSTREAM_ERROR",
        "UPSTREAM_UNAVAILABLE",
    ],
    typing.Any,
]
