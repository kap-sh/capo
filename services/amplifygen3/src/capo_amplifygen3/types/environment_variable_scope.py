"""Generated from Smithy shape ``com.amazonaws.amplifygen3#EnvironmentVariableScope``."""

from typing import Literal, TypeAlias, cast

EnvironmentVariableScope: TypeAlias = Literal[
    "BUILD",
    "RUNTIME",
    "ALL",
    "BACKEND",
]


# --- restJson1 ser/de ---
def _serialize_json(value: EnvironmentVariableScope) -> str:
    return value


def _deserialize_json(data: str) -> EnvironmentVariableScope:
    return cast(EnvironmentVariableScope, data)
