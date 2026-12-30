"""Generated from Smithy shape ``com.amazonaws.geomaps#Buildings``."""

from typing import Literal, TypeAlias

Buildings: TypeAlias = Literal["Buildings3D",]


# --- restJson1 ser/de ---
def serialize_json(value: Buildings) -> str:
    return value
