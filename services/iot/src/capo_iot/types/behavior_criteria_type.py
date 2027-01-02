"""Generated from Smithy shape ``com.amazonaws.iot#BehaviorCriteriaType``."""

from typing import Literal, TypeAlias

BehaviorCriteriaType: TypeAlias = Literal[
    "STATIC",
    "STATISTICAL",
    "MACHINE_LEARNING",
]


# --- restJson1 ser/de ---
def _serialize_json(value: BehaviorCriteriaType) -> str:
    return value
