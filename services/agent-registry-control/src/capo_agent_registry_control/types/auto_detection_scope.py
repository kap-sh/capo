"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#AutoDetectionScope``."""

from typing import Literal, TypeAlias, cast

AutoDetectionScope: TypeAlias = Literal[
    "ORGANIZATION",
    "ACCOUNT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AutoDetectionScope) -> str:
    return value


def _deserialize_json(data: str) -> AutoDetectionScope:
    return cast(AutoDetectionScope, data)
