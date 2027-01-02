"""Generated from Smithy shape ``com.amazonaws.connect#PersonaCooperativeness``."""

from typing import Literal, TypeAlias, cast

PersonaCooperativeness: TypeAlias = Literal[
    "NEUTRAL",
    "COOPERATIVE",
    "UNCOOPERATIVE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PersonaCooperativeness) -> str:
    return value


def _deserialize_json(data: str) -> PersonaCooperativeness:
    return cast(PersonaCooperativeness, data)
