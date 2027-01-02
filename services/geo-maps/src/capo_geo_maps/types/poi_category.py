"""Generated from Smithy shape ``com.amazonaws.geomaps#PoiCategory``."""

from typing import Literal, TypeAlias

PoiCategory: TypeAlias = Literal[
    "FoodAndDrink",
    "Entertainment",
    "SightsAndMuseums",
    "Transportation",
    "Accommodations",
    "LeisureAndOutdoor",
    "Shopping",
    "BusinessAndServices",
    "FacilitiesAndBuildings",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PoiCategory) -> str:
    return value
