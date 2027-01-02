"""Generated from Smithy shape ``com.amazonaws.georoutes#RoadSnapTravelMode``."""

from typing import Literal, TypeAlias

RoadSnapTravelMode: TypeAlias = Literal[
    "Car",
    "Pedestrian",
    "Scooter",
    "Truck",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RoadSnapTravelMode) -> str:
    return value
