"""Generated from Smithy shape ``com.amazonaws.geoplaces#GeocodeFilterPlaceType``."""

from typing import Literal, TypeAlias

GeocodeFilterPlaceType: TypeAlias = Literal[
    "Locality",
    "PostalCode",
    "Intersection",
    "Street",
    "PointAddress",
    "InterpolatedAddress",
    "SecondaryAddress",
    "PointOfInterest",
    "Country",
    "Region",
]


# --- restJson1 ser/de ---
def _serialize_json(value: GeocodeFilterPlaceType) -> str:
    return value
