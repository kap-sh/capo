"""Generated from Smithy shape ``com.amazonaws.georoutes#IsolineHazardousCargoType``."""

from typing import Literal, TypeAlias

IsolineHazardousCargoType: TypeAlias = Literal[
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
def _serialize_json(value: IsolineHazardousCargoType) -> str:
    return value
