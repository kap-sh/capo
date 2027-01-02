"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteMatrixTravelMode``."""

from typing import Literal, TypeAlias

RouteMatrixTravelMode: TypeAlias = Literal[
    "Car",
    "Pedestrian",
    "Scooter",
    "Truck",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RouteMatrixTravelMode) -> str:
    return value
