"""Generated from Smithy shape ``com.amazonaws.geoplaces#AutocompleteFilterPlaceType``."""

from typing import Literal, TypeAlias

AutocompleteFilterPlaceType: TypeAlias = Literal[
    "Locality",
    "PostalCode",
    "Street",
    "Intersection",
    "PointAddress",
    "InterpolatedAddress",
    "Country",
    "Region",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AutocompleteFilterPlaceType) -> str:
    return value
