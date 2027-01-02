"""Generated from Smithy shape ``com.amazonaws.polly#CustomVoiceLanguageCode``."""

from typing import Literal, TypeAlias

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
def _serialize_json(value: CustomVoiceLanguageCode) -> str:
    return value
