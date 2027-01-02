"""Generated from Smithy shape ``com.amazonaws.geomaps#MapStyle``."""

from typing import Literal, TypeAlias

MapStyle: TypeAlias = Literal[
    "Standard",
    "Monochrome",
    "Hybrid",
    "Satellite",
]


# --- restJson1 ser/de ---
def _serialize_json(value: MapStyle) -> str:
    return value
