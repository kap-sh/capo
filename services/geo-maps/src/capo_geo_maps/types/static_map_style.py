"""Generated from Smithy shape ``com.amazonaws.geomaps#StaticMapStyle``."""

from typing import Literal, TypeAlias

StaticMapStyle: TypeAlias = Literal[
    "Satellite",
    "Standard",
]


# --- restJson1 ser/de ---
def serialize_json(value: StaticMapStyle) -> str:
    return value
