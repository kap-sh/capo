"""Generated from Smithy shape ``com.amazonaws.geomaps#TileAdditionalFeature``."""

from typing import Literal, TypeAlias

TileAdditionalFeature: TypeAlias = Literal[
    "ContourLines",
    "Hillshade",
    "Logistics",
    "Transit",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TileAdditionalFeature) -> str:
    return value
