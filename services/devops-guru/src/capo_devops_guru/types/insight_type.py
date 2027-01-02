"""Generated from Smithy shape ``com.amazonaws.devopsguru#InsightType``."""

from typing import Literal, TypeAlias

InsightType: TypeAlias = Literal[
    "REACTIVE",
    "PROACTIVE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: InsightType) -> str:
    return value
