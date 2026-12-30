"""Generated from Smithy shape ``com.amazonaws.backup#VaultState``."""

from typing import Literal, TypeAlias, cast

VaultState: TypeAlias = Literal[
    "CREATING",
    "AVAILABLE",
    "FAILED",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> VaultState:
    return cast(VaultState, data)
