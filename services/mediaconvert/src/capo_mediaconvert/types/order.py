"""Generated from Smithy shape ``com.amazonaws.mediaconvert#Order``."""

from typing import Literal, TypeAlias

"""Optional. When you request lists of resources, you can specify whether they are sorted in ASCENDING or DESCENDING order. Default varies by resource."""
Order: TypeAlias = Literal[
    "ASCENDING",
    "DESCENDING",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Order) -> str:
    return value
