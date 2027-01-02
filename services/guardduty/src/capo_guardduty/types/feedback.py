"""Generated from Smithy shape ``com.amazonaws.guardduty#Feedback``."""

from typing import Literal, TypeAlias

Feedback: TypeAlias = Literal[
    "USEFUL",
    "NOT_USEFUL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Feedback) -> str:
    return value
