"""Generated from Smithy shape ``com.amazonaws.geoplaces#ReverseGeocodeAdditionalFeature``."""

from typing import Literal, TypeAlias

ReverseGeocodeAdditionalFeature: TypeAlias = Literal[
    "TimeZone",
    "Access",
    "Intersections",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ReverseGeocodeAdditionalFeature) -> str:
    return value
