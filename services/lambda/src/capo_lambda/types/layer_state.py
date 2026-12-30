"""Generated from Smithy shape ``com.amazonaws.lambda#LayerState``."""

from typing import Literal, TypeAlias, cast

LayerState: TypeAlias = Literal[
    "Active",
    "Deleting",
    "Failed",
    "Pending",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> LayerState:
    return cast(LayerState, data)
