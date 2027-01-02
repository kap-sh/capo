"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#SpeechModelPreference``."""

from typing import Literal, TypeAlias, cast

SpeechModelPreference: TypeAlias = Literal[
    "Standard",
    "Neural",
    "Deepgram",
    "Advanced",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SpeechModelPreference) -> str:
    return value


def _deserialize_json(data: str) -> SpeechModelPreference:
    return cast(SpeechModelPreference, data)
