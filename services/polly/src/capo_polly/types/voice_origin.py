"""Generated from Smithy shape ``com.amazonaws.polly#VoiceOrigin``."""

from typing import Literal, TypeAlias, cast

VoiceOrigin: TypeAlias = Literal[
    "aws",
    "customer",
]


# --- restJson1 ser/de ---
def serialize_json(value: VoiceOrigin) -> str:
    return value


def deserialize_json(data: str) -> VoiceOrigin:
    return cast(VoiceOrigin, data)
