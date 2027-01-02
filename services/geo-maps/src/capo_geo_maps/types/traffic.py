"""Generated from Smithy shape ``com.amazonaws.geomaps#Traffic``."""

from typing import Literal, TypeAlias

Traffic: TypeAlias = Literal[
    "All",
    "Congestion",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Traffic) -> str:
    return value
