"""Generated from Smithy shape ``com.amazonaws.neptunedata#Parallelism``."""

from typing import Literal, TypeAlias

Parallelism: TypeAlias = Literal[
    "LOW",
    "MEDIUM",
    "HIGH",
    "OVERSUBSCRIBE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Parallelism) -> str:
    return value
