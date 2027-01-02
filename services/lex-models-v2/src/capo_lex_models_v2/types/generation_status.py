"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#GenerationStatus``."""

from typing import Literal, TypeAlias, cast

GenerationStatus: TypeAlias = Literal[
    "Failed",
    "Complete",
    "InProgress",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> GenerationStatus:
    return cast(GenerationStatus, data)
