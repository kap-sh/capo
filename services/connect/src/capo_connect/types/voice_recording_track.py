"""Generated from Smithy shape ``com.amazonaws.connect#VoiceRecordingTrack``."""

from typing import Literal, TypeAlias

VoiceRecordingTrack: TypeAlias = Literal[
    "FROM_AGENT",
    "TO_AGENT",
    "ALL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: VoiceRecordingTrack) -> str:
    return value
