"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteTollVehicleCategory``."""

from typing import Literal, TypeAlias

RouteTollVehicleCategory: TypeAlias = Literal["Minibus",]


# --- restJson1 ser/de ---
def _serialize_json(value: RouteTollVehicleCategory) -> str:
    return value
