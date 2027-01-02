"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#Pronouns``."""

from typing import Literal, TypeAlias

Pronouns: TypeAlias = Literal[
    "HE_HIM",
    "SHE_HER",
    "THEY_THEM",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Pronouns) -> str:
    return value
