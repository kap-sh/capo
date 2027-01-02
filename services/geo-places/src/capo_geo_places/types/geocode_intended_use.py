"""Generated from Smithy shape ``com.amazonaws.geoplaces#GeocodeIntendedUse``."""

from typing import Literal, TypeAlias

GeocodeIntendedUse: TypeAlias = Literal[
    "SingleUse",
    "Storage",
]


# --- restJson1 ser/de ---
def _serialize_json(value: GeocodeIntendedUse) -> str:
    return value
