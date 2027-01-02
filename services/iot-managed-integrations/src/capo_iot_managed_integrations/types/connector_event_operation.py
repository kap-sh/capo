"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#ConnectorEventOperation``."""

from typing import Literal, TypeAlias

ConnectorEventOperation: TypeAlias = Literal[
    "DEVICE_COMMAND_RESPONSE",
    "DEVICE_DISCOVERY",
    "DEVICE_EVENT",
    "DEVICE_COMMAND_REQUEST",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ConnectorEventOperation) -> str:
    return value
