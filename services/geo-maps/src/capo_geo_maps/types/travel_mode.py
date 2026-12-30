"""Generated from Smithy shape ``com.amazonaws.geomaps#TravelMode``."""

from typing import Literal, TypeAlias

TravelMode: TypeAlias = Literal[
    "Transit",
    "Truck",
]


# --- restJson1 ser/de ---
def serialize_json(value: TravelMode) -> str:
    return value
