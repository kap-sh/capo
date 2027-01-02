"""Generated from Smithy shape ``com.amazonaws.amplifygen3#PlanTier``."""

from typing import Literal, TypeAlias

PlanTier: TypeAlias = Literal[
    "BASIC",
    "PRO",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PlanTier) -> str:
    return value
