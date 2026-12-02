"""Generated from Smithy shape ``com.amazonaws.connect#PersonaVoiceEngine``."""

from typing import Literal, TypeAlias, cast

PersonaVoiceEngine: TypeAlias = Literal[
    "STANDARD",
    "NEURAL",
    "GENERATIVE",
]


# --- restJson1 ser/de ---
def serialize_json(value: PersonaVoiceEngine) -> str:
    return value


def deserialize_json(data: str) -> PersonaVoiceEngine:
    return cast(PersonaVoiceEngine, data)
