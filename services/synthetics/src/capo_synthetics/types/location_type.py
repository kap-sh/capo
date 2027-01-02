"""Generated from Smithy shape ``com.amazonaws.synthetics#LocationType``."""

from typing import Literal, TypeAlias, cast

LocationType: TypeAlias = Literal[
    "Primary",
    "Replica",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> LocationType:
    return cast(LocationType, data)
