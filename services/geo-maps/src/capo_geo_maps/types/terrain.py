"""Generated from Smithy shape ``com.amazonaws.geomaps#Terrain``."""

from typing import Literal, TypeAlias

Terrain: TypeAlias = Literal[
    "Hillshade",
    "Terrain3D",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Terrain) -> str:
    return value
