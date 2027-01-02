"""Generated from Smithy shape ``com.amazonaws.quicksight#AudioExtractionStatus``."""

from typing import Literal, TypeAlias, cast

AudioExtractionStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AudioExtractionStatus) -> str:
    return value


def _deserialize_json(data: str) -> AudioExtractionStatus:
    return cast(AudioExtractionStatus, data)
