"""Generated from Smithy shape ``com.amazonaws.connecthealth#Pronouns``."""

from typing import Literal, TypeAlias, cast

Pronouns: TypeAlias = Literal[
    "HE_HIM",
    "SHE_HER",
    "THEY_THEM",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Pronouns) -> str:
    return value


def _deserialize_json(data: str) -> Pronouns:
    return cast(Pronouns, data)
