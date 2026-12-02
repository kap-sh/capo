"""Generated from Smithy shape ``com.amazonaws.polly#VoiceStatus``."""

from typing import Literal, TypeAlias, cast

VoiceStatus: TypeAlias = Literal[
    "pending",
    "active",
    "failed",
]


# --- restJson1 ser/de ---
def serialize_json(value: VoiceStatus) -> str:
    return value


def deserialize_json(data: str) -> VoiceStatus:
    return cast(VoiceStatus, data)
