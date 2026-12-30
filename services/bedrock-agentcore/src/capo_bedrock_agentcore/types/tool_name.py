"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#ToolName``."""

from typing import Literal, TypeAlias

ToolName: TypeAlias = Literal[
    "executeCode",
    "executeCommand",
    "readFiles",
    "listFiles",
    "removeFiles",
    "writeFiles",
    "startCommandExecution",
    "getTask",
    "stopTask",
]


# --- restJson1 ser/de ---
def serialize_json(value: ToolName) -> str:
    return value
