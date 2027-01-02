"""Generated from Smithy shape ``com.amazonaws.inspector2#StopCisSessionStatus``."""

from typing import Literal, TypeAlias

StopCisSessionStatus: TypeAlias = Literal[
    "SUCCESS",
    "FAILED",
    "INTERRUPTED",
    "UNSUPPORTED_OS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: StopCisSessionStatus) -> str:
    return value
