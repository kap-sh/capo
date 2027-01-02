"""Generated from Smithy shape ``com.amazonaws.connect#ParticipantTimerType``."""

from typing import Literal, TypeAlias

ParticipantTimerType: TypeAlias = Literal[
    "IDLE",
    "DISCONNECT_NONCUSTOMER",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ParticipantTimerType) -> str:
    return value
