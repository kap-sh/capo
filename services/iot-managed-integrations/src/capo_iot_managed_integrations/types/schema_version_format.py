"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#SchemaVersionFormat``."""

from typing import Literal, TypeAlias

SchemaVersionFormat: TypeAlias = Literal[
    "AWS",
    "ZCL",
    "CONNECTOR",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SchemaVersionFormat) -> str:
    return value
