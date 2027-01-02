"""Generated from Smithy shape ``com.amazonaws.georoutes#RoadSnapHazardousCargoType``."""

from typing import Literal, TypeAlias

RoadSnapHazardousCargoType: TypeAlias = Literal[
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
def _serialize_json(value: RoadSnapHazardousCargoType) -> str:
    return value
