"""Generated from Smithy shape ``com.amazonaws.guardduty#SummaryFormat``."""

from typing import Literal, TypeAlias

SummaryFormat: TypeAlias = Literal[
    "STRING",
    "STRUCTURED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SummaryFormat) -> str:
    return value
