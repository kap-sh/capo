"""Generated from Smithy shape ``com.amazonaws.clouddirectory#ConsistencyLevel``."""

from typing import Literal, TypeAlias

ConsistencyLevel: TypeAlias = Literal[
    "SERIALIZABLE",
    "EVENTUAL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ConsistencyLevel) -> str:
    return value
