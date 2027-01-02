"""Generated from Smithy shape ``com.amazonaws.connectparticipant#ScanDirection``."""

from typing import Literal, TypeAlias

ScanDirection: TypeAlias = Literal[
    "FORWARD",
    "BACKWARD",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ScanDirection) -> str:
    return value
