"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteVehicleMode``."""

from typing import Literal, TypeAlias

RouteVehicleMode: TypeAlias = Literal[
    "All",
    "Car",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RouteVehicleMode) -> str:
    return value
