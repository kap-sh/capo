"""Generated from Smithy shape ``com.amazonaws.connect#TrafficType``."""

from typing import Literal, TypeAlias

TrafficType: TypeAlias = Literal[
    "GENERAL",
    "CAMPAIGN",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TrafficType) -> str:
    return value
