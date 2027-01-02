"""Generated from Smithy shape ``com.amazonaws.geomaps#ContourDensity``."""

from typing import Literal, TypeAlias

ContourDensity: TypeAlias = Literal[
    "Low",
    "Medium",
    "High",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ContourDensity) -> str:
    return value
