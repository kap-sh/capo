"""Generated from Smithy shape ``com.amazonaws.greengrassv2#DeploymentHistoryFilter``."""

from typing import Literal, TypeAlias

DeploymentHistoryFilter: TypeAlias = Literal[
    "ALL",
    "LATEST_ONLY",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DeploymentHistoryFilter) -> str:
    return value
