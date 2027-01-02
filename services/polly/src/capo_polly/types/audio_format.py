"""Generated from Smithy shape ``com.amazonaws.polly#AudioFormat``."""

from typing import Literal, TypeAlias, cast

AudioFormat: TypeAlias = Literal[
    "wav",
    "flac",
    "ogg_vorbis",
    "mp3",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AudioFormat) -> str:
    return value


def _deserialize_json(data: str) -> AudioFormat:
    return cast(AudioFormat, data)
