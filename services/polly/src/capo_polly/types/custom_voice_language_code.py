"""Generated from Smithy shape ``com.amazonaws.polly#CustomVoiceLanguageCode``."""

from typing import Literal, TypeAlias, cast

CustomVoiceLanguageCode: TypeAlias = Literal[
    "de-DE",
    "en-US",
    "es-US",
    "fr-FR",
    "hi-IN",
    "it-IT",
    "pt-BR",
]


# --- restJson1 ser/de ---
def serialize_json(value: CustomVoiceLanguageCode) -> str:
    return value


def deserialize_json(data: str) -> CustomVoiceLanguageCode:
    return cast(CustomVoiceLanguageCode, data)
