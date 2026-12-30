"""Generated from Smithy shape ``com.amazonaws.greengrassv2#VendorGuidance``."""

from typing import Literal, TypeAlias, cast

VendorGuidance: TypeAlias = Literal[
    "ACTIVE",
    "DISCONTINUED",
    "DELETED",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> VendorGuidance:
    return cast(VendorGuidance, data)
