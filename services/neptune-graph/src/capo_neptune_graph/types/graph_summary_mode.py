"""Generated from Smithy shape ``com.amazonaws.neptunegraph#GraphSummaryMode``."""

from typing import Literal, TypeAlias

GraphSummaryMode: TypeAlias = Literal[
    "BASIC",
    "DETAILED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: GraphSummaryMode) -> str:
    return value
