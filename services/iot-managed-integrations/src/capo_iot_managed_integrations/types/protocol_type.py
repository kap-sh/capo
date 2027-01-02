"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#ProtocolType``."""

from typing import Literal, TypeAlias

ProtocolType: TypeAlias = Literal[
    "ZWAVE",
    "ZIGBEE",
    "CUSTOM",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ProtocolType) -> str:
    return value
