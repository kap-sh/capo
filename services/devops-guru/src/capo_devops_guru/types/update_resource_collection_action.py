"""Generated from Smithy shape ``com.amazonaws.devopsguru#UpdateResourceCollectionAction``."""

from typing import Literal, TypeAlias

UpdateResourceCollectionAction: TypeAlias = Literal[
    "ADD",
    "REMOVE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateResourceCollectionAction) -> str:
    return value
