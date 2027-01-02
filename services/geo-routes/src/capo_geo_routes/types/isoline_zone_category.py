"""Generated from Smithy shape ``com.amazonaws.georoutes#IsolineZoneCategory``."""

from typing import Literal, TypeAlias

IsolineZoneCategory: TypeAlias = Literal[
    "CongestionPricing",
    "Environmental",
    "Vignette",
]


# --- restJson1 ser/de ---
def _serialize_json(value: IsolineZoneCategory) -> str:
    return value
