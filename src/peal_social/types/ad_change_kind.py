from __future__ import annotations
import typing
from typing import Any

AdChangeKind = typing.Union[
    typing.Literal[
        "pauseCampaign",
        "resumeCampaign",
        "updateBudget",
        "createPausedCampaign",
        "boostOrganicPost",
        "addNegativeKeyword",
    ],
    typing.Any,
]
