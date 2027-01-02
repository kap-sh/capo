"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteMatrixTruckType``."""

from typing import Literal, TypeAlias

RouteMatrixTruckType: TypeAlias = Literal[
    "LightTruck",
    "StraightTruck",
    "Tractor",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RouteMatrixTruckType) -> str:
    return value
