"""Generated from Smithy shape ``com.amazonaws.geoplaces#GetPlaceAddressNamesMode``."""

from typing import Literal, TypeAlias

GetPlaceAddressNamesMode: TypeAlias = Literal["Administrative",]


# --- restJson1 ser/de ---
def serialize_json(value: GetPlaceAddressNamesMode) -> str:
    return value
