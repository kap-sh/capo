"""Generated from Smithy shape ``com.amazonaws.geoplaces#SuggestTravelMode``."""

from typing import Literal, TypeAlias

SuggestTravelMode: TypeAlias = Literal[
    "Car",
    "Scooter",
    "Truck",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SuggestTravelMode) -> str:
    return value
