"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#NestedVirtualization``."""

from typing import Literal, TypeAlias, cast

NestedVirtualization: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: NestedVirtualization) -> str:
    return value


def _deserialize_json(data: str) -> NestedVirtualization:
    return cast(NestedVirtualization, data)
