"""Generated from Smithy shape ``com.amazonaws.lambda#State``."""

from typing import Literal, TypeAlias, cast

State: TypeAlias = Literal[
    "Pending",
    "Active",
    "Inactive",
    "Failed",
    "Deactivating",
    "Deactivated",
    "ActiveNonInvocable",
    "Deleting",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> State:
    return cast(State, data)
