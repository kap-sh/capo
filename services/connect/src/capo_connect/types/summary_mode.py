"""Generated from Smithy shape ``com.amazonaws.connect#SummaryMode``."""

from typing import Literal, TypeAlias

SummaryMode: TypeAlias = Literal[
    "PostContact",
    "AutomatedInteraction",
    "ContactChain",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SummaryMode) -> str:
    return value
