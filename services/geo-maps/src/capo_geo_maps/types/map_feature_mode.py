"""Generated from Smithy shape ``com.amazonaws.geomaps#MapFeatureMode``."""

from typing import Literal, TypeAlias

MapFeatureMode: TypeAlias = Literal[
    "Enabled",
    "Disabled",
]


# --- restJson1 ser/de ---
def _serialize_json(value: MapFeatureMode) -> str:
    return value
