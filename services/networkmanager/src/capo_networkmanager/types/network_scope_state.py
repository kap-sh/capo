"""Generated from Smithy shape ``com.amazonaws.networkmanager#NetworkScopeState``."""

from typing import Literal, TypeAlias, cast

NetworkScopeState: TypeAlias = Literal[
    "PENDING",
    "AVAILABLE",
    "UPDATING",
    "DELETING",
    "DELETED",
    "FAILED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> NetworkScopeState:
    return cast(NetworkScopeState, data)
