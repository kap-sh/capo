"""Generated from Smithy shape ``com.amazonaws.appmonetization#ComparableMechanism``."""

from typing import Literal, TypeAlias

"""How a comparable app charges."""
ComparableMechanism: TypeAlias = Literal[
    "PAID_SUB",
    "PER_REQUEST",
    "FREE_CAPPED",
    "FREEMIUM",
    "ONE_TIME",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ComparableMechanism) -> str:
    return value
