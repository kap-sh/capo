"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#SignalType``."""

from typing import Literal, TypeAlias

SignalType: TypeAlias = Literal[
    "LOG",
    "METRIC",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SignalType) -> str:
    return value
