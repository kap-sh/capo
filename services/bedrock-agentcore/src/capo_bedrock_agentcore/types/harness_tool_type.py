"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#HarnessToolType``."""

from typing import Literal, TypeAlias

HarnessToolType: TypeAlias = Literal[
    "remote_mcp",
    "agentcore_browser",
    "agentcore_gateway",
    "inline_function",
    "agentcore_code_interpreter",
]


# --- restJson1 ser/de ---
def _serialize_json(value: HarnessToolType) -> str:
    return value
