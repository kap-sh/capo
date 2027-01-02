"""Generated from Smithy shape ``com.amazonaws.greengrass#UpdateAgentLogLevel``."""

from typing import Literal, TypeAlias

"""The minimum level of log statements that should be logged by the OTA Agent during an update."""
UpdateAgentLogLevel: TypeAlias = Literal[
    "NONE",
    "TRACE",
    "DEBUG",
    "VERBOSE",
    "INFO",
    "WARN",
    "ERROR",
    "FATAL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateAgentLogLevel) -> str:
    return value
