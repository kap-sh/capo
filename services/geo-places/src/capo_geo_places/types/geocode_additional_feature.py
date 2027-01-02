"""Generated from Smithy shape ``com.amazonaws.geoplaces#GeocodeAdditionalFeature``."""

from typing import Literal, TypeAlias

GeocodeAdditionalFeature: TypeAlias = Literal[
    "TimeZone",
    "Access",
    "SecondaryAddresses",
    "Intersections",
]


# --- restJson1 ser/de ---
def _serialize_json(value: GeocodeAdditionalFeature) -> str:
    return value
