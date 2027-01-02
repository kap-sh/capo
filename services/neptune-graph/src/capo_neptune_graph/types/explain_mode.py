"""Generated from Smithy shape ``com.amazonaws.neptunegraph#ExplainMode``."""

from typing import Literal, TypeAlias

ExplainMode: TypeAlias = Literal[
    "STATIC",
    "DETAILS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ExplainMode) -> str:
    return value
