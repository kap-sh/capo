"""Generated from Smithy shape ``com.amazonaws.geoplaces#ReverseGeocodeFilterPlaceType``."""

from typing import Literal, TypeAlias

ReverseGeocodeFilterPlaceType: TypeAlias = Literal[
    "Locality",
    "Intersection",
    "Street",
    "PointAddress",
    "InterpolatedAddress",
    "SecondaryAddress",
    "PointOfInterest",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ReverseGeocodeFilterPlaceType) -> str:
    return value
