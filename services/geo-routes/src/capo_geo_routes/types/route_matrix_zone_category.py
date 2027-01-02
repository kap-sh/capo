"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteMatrixZoneCategory``."""

from typing import Literal, TypeAlias

RouteMatrixZoneCategory: TypeAlias = Literal[
    "CongestionPricing",
    "Environmental",
    "Vignette",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RouteMatrixZoneCategory) -> str:
    return value
