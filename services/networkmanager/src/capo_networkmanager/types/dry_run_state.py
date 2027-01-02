"""Generated from Smithy shape ``com.amazonaws.networkmanager#DryRunState``."""

from typing import Literal, TypeAlias, cast

DryRunState: TypeAlias = Literal[
    "PENDING",
    "AVAILABLE",
    "STALE",
    "FAILED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> DryRunState:
    return cast(DryRunState, data)
