"""Generated from Smithy shape ``com.amazonaws.fis#SafetyLeverStatusInput``."""

from typing import Literal, TypeAlias

SafetyLeverStatusInput: TypeAlias = Literal[
    "disengaged",
    "engaged",
]


# --- restJson1 ser/de ---
def serialize_json(value: SafetyLeverStatusInput) -> str:
    return value
