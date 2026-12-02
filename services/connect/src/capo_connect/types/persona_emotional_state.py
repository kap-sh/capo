"""Generated from Smithy shape ``com.amazonaws.connect#PersonaEmotionalState``."""

from typing import Literal, TypeAlias, cast

PersonaEmotionalState: TypeAlias = Literal[
    "NEUTRAL",
    "FRUSTRATED",
    "ANGRY",
    "ANXIOUS",
    "HAPPY",
    "CONFUSED",
]


# --- restJson1 ser/de ---
def serialize_json(value: PersonaEmotionalState) -> str:
    return value


def deserialize_json(data: str) -> PersonaEmotionalState:
    return cast(PersonaEmotionalState, data)
