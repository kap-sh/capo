"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteTravelMode``."""

from typing import Literal, TypeAlias

RouteTravelMode: TypeAlias = Literal[
    "Car",
    "Pedestrian",
    "Scooter",
    "Truck",
    "Intermodal",
    "Transit",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RouteTravelMode) -> str:
    return value
