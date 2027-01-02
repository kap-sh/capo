"""Generated from Smithy shape ``com.amazonaws.geoplaces#ReverseGeocodeAddressNamesMode``."""

from typing import Literal, TypeAlias

ReverseGeocodeAddressNamesMode: TypeAlias = Literal["Administrative",]


# --- restJson1 ser/de ---
def _serialize_json(value: ReverseGeocodeAddressNamesMode) -> str:
    return value
