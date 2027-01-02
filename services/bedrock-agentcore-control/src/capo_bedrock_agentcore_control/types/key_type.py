"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#KeyType``."""

from typing import Literal, TypeAlias, cast

KeyType: TypeAlias = Literal[
    "CustomerManagedKey",
    "ServiceManagedKey",
]


# --- restJson1 ser/de ---
def _serialize_json(value: KeyType) -> str:
    return value


def _deserialize_json(data: str) -> KeyType:
    return cast(KeyType, data)
