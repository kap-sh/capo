"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#EncryptionSource``."""

from typing import Literal, TypeAlias, cast

EncryptionSource: TypeAlias = Literal[
    "INHERITED",
    "PROVIDER_OVERRIDE",
]


# --- restJson1 ser/de ---
def serialize_json(value: EncryptionSource) -> str:
    return value


def deserialize_json(data: str) -> EncryptionSource:
    return cast(EncryptionSource, data)
