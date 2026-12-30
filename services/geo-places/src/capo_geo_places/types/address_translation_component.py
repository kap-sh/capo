"""Generated from Smithy shape ``com.amazonaws.geoplaces#AddressTranslationComponent``."""

from typing import Literal, TypeAlias

AddressTranslationComponent: TypeAlias = Literal[
    "District",
    "Locality",
    "Region",
    "SubRegion",
]


# --- restJson1 ser/de ---
def serialize_json(value: AddressTranslationComponent) -> str:
    return value
