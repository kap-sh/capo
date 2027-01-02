"""Generated from Smithy shape ``com.amazonaws.geoplaces#ReverseGeocodeIntendedUse``."""

from typing import Literal, TypeAlias

ReverseGeocodeIntendedUse: TypeAlias = Literal[
    "SingleUse",
    "Storage",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ReverseGeocodeIntendedUse) -> str:
    return value
