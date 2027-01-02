"""Generated from Smithy shape ``com.amazonaws.amplifygen3#EnvironmentVariableType``."""

from typing import Literal, TypeAlias, cast

EnvironmentVariableType: TypeAlias = Literal[
    "PLAINTEXT",
    "SENSITIVE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: EnvironmentVariableType) -> str:
    return value


def _deserialize_json(data: str) -> EnvironmentVariableType:
    return cast(EnvironmentVariableType, data)
