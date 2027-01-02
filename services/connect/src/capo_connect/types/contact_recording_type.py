"""Generated from Smithy shape ``com.amazonaws.connect#ContactRecordingType``."""

from typing import Literal, TypeAlias

ContactRecordingType: TypeAlias = Literal[
    "AGENT",
    "IVR",
    "SCREEN",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ContactRecordingType) -> str:
    return value
