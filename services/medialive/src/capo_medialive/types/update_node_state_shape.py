"""Generated from Smithy shape ``com.amazonaws.medialive#UpdateNodeStateShape``."""

from typing import Literal, TypeAlias

"""Used in UpdateNodeStateRequest."""
UpdateNodeStateShape: TypeAlias = Literal[
    "ACTIVE",
    "DRAINING",
]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateNodeStateShape) -> str:
    return value
