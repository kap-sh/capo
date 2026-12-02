"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#SecretSource``."""

from typing import Literal, TypeAlias, cast

SecretSource: TypeAlias = Literal[
    "MANAGED",
    "EXTERNAL",
]


# --- restJson1 ser/de ---
def serialize_json(value: SecretSource) -> str:
    return value


def deserialize_json(data: str) -> SecretSource:
    return cast(SecretSource, data)
