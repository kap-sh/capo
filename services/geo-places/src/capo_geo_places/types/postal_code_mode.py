"""Generated from Smithy shape ``com.amazonaws.geoplaces#PostalCodeMode``."""

from typing import Literal, TypeAlias

PostalCodeMode: TypeAlias = Literal[
    "MergeAllSpannedLocalities",
    "EnumerateSpannedLocalities",
    "EnumerateSpannedDistricts",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PostalCodeMode) -> str:
    return value
