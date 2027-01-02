"""Generated from Smithy shape ``com.amazonaws.eks#ResolveConflicts``."""

from typing import Literal, TypeAlias

ResolveConflicts: TypeAlias = Literal[
    "OVERWRITE",
    "NONE",
    "PRESERVE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResolveConflicts) -> str:
    return value
