"""Generated from Smithy shape ``com.amazonaws.geoplaces#GeocodeAddressNamesMode``."""

from typing import Literal, TypeAlias

GeocodeAddressNamesMode: TypeAlias = Literal[
    "Matched",
    "Administrative",
]


# --- restJson1 ser/de ---
def serialize_json(value: GeocodeAddressNamesMode) -> str:
    return value
