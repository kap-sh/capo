"""Generated from Smithy shape ``com.amazonaws.geoplaces#SearchTextTravelMode``."""

from typing import Literal, TypeAlias

SearchTextTravelMode: TypeAlias = Literal[
    "Car",
    "Scooter",
    "Truck",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchTextTravelMode) -> str:
    return value
