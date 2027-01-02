"""Generated from Smithy shape ``com.amazonaws.georoutes#WaypointOptimizationTravelMode``."""

from typing import Literal, TypeAlias

WaypointOptimizationTravelMode: TypeAlias = Literal[
    "Car",
    "Pedestrian",
    "Scooter",
    "Truck",
]


# --- restJson1 ser/de ---
def _serialize_json(value: WaypointOptimizationTravelMode) -> str:
    return value
