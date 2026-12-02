"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#ClientSecretSource``."""

from typing import Literal, TypeAlias, cast

ClientSecretSource: TypeAlias = Literal[
    "MANAGED",
    "EXTERNAL",
]


# --- restJson1 ser/de ---
def serialize_json(value: ClientSecretSource) -> str:
    return value


def deserialize_json(data: str) -> ClientSecretSource:
    return cast(ClientSecretSource, data)
