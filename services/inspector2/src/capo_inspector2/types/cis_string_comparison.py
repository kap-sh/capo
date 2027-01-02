"""Generated from Smithy shape ``com.amazonaws.inspector2#CisStringComparison``."""

from typing import Literal, TypeAlias

CisStringComparison: TypeAlias = Literal[
    "EQUALS",
    "PREFIX",
    "NOT_EQUALS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: CisStringComparison) -> str:
    return value
