"""Generated from Smithy shape ``com.amazonaws.iot#CommandParameterType``."""

from typing import Literal, TypeAlias, cast

CommandParameterType: TypeAlias = Literal[
    "STRING",
    "INTEGER",
    "DOUBLE",
    "LONG",
    "UNSIGNEDLONG",
    "BOOLEAN",
    "BINARY",
]


# --- restJson1 ser/de ---
def _serialize_json(value: CommandParameterType) -> str:
    return value


def _deserialize_json(data: str) -> CommandParameterType:
    return cast(CommandParameterType, data)
