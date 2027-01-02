"""Generated from Smithy shape ``com.amazonaws.georoutes#WaypointOptimizationHazardousCargoType``."""

from typing import Literal, TypeAlias

WaypointOptimizationHazardousCargoType: TypeAlias = Literal[
    "Combustible",
    "Corrosive",
    "Explosive",
    "Flammable",
    "Gas",
    "HarmfulToWater",
    "Organic",
    "Other",
    "Poison",
    "PoisonousInhalation",
    "Radioactive",
]


# --- restJson1 ser/de ---
def _serialize_json(value: WaypointOptimizationHazardousCargoType) -> str:
    return value
