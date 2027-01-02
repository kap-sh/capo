"""Generated from Smithy shape ``com.amazonaws.artifact#AcceptanceType``."""

from typing import Literal, TypeAlias, cast

AcceptanceType: TypeAlias = Literal[
    "PASSTHROUGH",
    "EXPLICIT",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> AcceptanceType:
    return cast(AcceptanceType, data)
