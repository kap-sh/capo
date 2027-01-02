"""Generated from Smithy shape ``com.amazonaws.lambda#LayerStateFilter``."""

from typing import Literal, TypeAlias

LayerStateFilter: TypeAlias = Literal[
    "None",
    "Active",
    "Deleting",
    "Failed",
    "Pending",
]


# --- restJson1 ser/de ---
def _serialize_json(value: LayerStateFilter) -> str:
    return value
