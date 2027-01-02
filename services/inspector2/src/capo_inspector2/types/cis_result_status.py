"""Generated from Smithy shape ``com.amazonaws.inspector2#CisResultStatus``."""

from typing import Literal, TypeAlias

CisResultStatus: TypeAlias = Literal[
    "PASSED",
    "FAILED",
    "SKIPPED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: CisResultStatus) -> str:
    return value
