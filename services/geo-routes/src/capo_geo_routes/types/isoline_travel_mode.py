"""Generated from Smithy shape ``com.amazonaws.georoutes#IsolineTravelMode``."""

from typing import Literal, TypeAlias

IsolineTravelMode: TypeAlias = Literal[
    "Car",
    "Pedestrian",
    "Scooter",
    "Truck",
]


# --- restJson1 ser/de ---
def serialize_json(value: IsolineTravelMode) -> str:
    return value
