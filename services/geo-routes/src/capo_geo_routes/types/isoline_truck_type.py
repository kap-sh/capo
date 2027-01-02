"""Generated from Smithy shape ``com.amazonaws.georoutes#IsolineTruckType``."""

from typing import Literal, TypeAlias

IsolineTruckType: TypeAlias = Literal[
    "LightTruck",
    "StraightTruck",
    "Tractor",
]


# --- restJson1 ser/de ---
def _serialize_json(value: IsolineTruckType) -> str:
    return value
